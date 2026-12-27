//! Endministrator first-person head/mask hiding and real-time backslash (\) mask toggle.
use std::path::PathBuf;
use std::sync::{
    atomic::{AtomicBool, Ordering},
    Mutex, OnceLock,
};

static ENABLE: AtomicBool = AtomicBool::new(false);

pub fn camera(on: bool) {
    ENABLE.store(on, Ordering::Relaxed);
}

#[link(name = "user32")]
unsafe extern "system" {
    fn GetForegroundWindow() -> isize;
    fn GetWindowThreadProcessId(hwnd: isize, pid: *mut u32) -> u32;
    fn GetAsyncKeyState(v: i32) -> i16;
}

struct Toggle {
    state: bool,
    last: bool,
    base: PathBuf,
}

impl Toggle {
    fn new() -> Self {
        let base = std::env::current_exe()
            .unwrap_or_default()
            .parent()
            .unwrap_or(std::path::Path::new("."))
            .join("mods");
        let state = matches!(
            std::fs::read_to_string(base.join("EndminMask.ini")),
            Ok(x) if x.trim() == "mask=1"
        );
        eprintln!("EndminMask initial={state}");
        Self { state, last: false, base }
    }

    fn step(&mut self) -> bool {
        let mut pid = 0;
        let pressed = unsafe {
            let w = GetForegroundWindow();
            if w != 0 {
                GetWindowThreadProcessId(w, &mut pid);
            }
            pid == std::process::id() && GetAsyncKeyState(0xdc) < 0
        };
        let trigger = pressed && !self.last;
        self.last = pressed;
        if trigger {
            self.state = !self.state;
            let path = self.base.join("EndminMask.ini");
            let tmp = self.base.join("EndminMask.ini.new");
            let ok = std::fs::write(&tmp, if self.state { "mask=1\n" } else { "mask=0\n" })
                .and_then(|_| std::fs::rename(tmp, path))
                .is_ok();
            eprintln!("EndminMask toggle={} save={}", self.state, ok);
        }
        self.state
    }
}

struct Profile {
    actor: u32,
    orig: &'static [u8],
    at: usize,
    clipped: &'static [u8],
    bare: &'static [u8],
}

fn profiles() -> &'static [Profile] {
    static PROFILES: OnceLock<Vec<Profile>> = OnceLock::new();
    PROFILES.get_or_init(|| {
        let mut b = &include_bytes!("fp.bin")[..];
        let mut v = Vec::new();
        while !b.is_empty() {
            let mut words = b[..16]
                .chunks_exact(4)
                .map(|x| u32::from_le_bytes(x.try_into().unwrap()));
            let actor = words.next().unwrap();
            let n = words.next().unwrap() as usize;
            let at = words.next().unwrap() as usize;
            let m = words.next().unwrap() as usize;
            b = &b[16..];
            let orig = &b[..n];
            let clipped = &b[n..n + m];
            b = &b[n + m..];
            let bare = if actor == 2 {
                let d = &b[..m];
                b = &b[m..];
                d
            } else {
                &orig[at..at + m]
            };
            assert!(at + m <= n);
            v.push(Profile { actor, orig, at, clipped, bare });
        }
        v
    })
}

struct Active {
    address: u64,
    id: u64,
    index: usize,
    mode: u8,
}

static ACTIVE: Mutex<Vec<Active>> = Mutex::new(Vec::new());

pub(super) fn observe(address: u64, id: u64, b: &[u8]) {
    if b.len() < 64000 || b.len() > 256000 {
        return;
    }
    for (index, p) in profiles().iter().enumerate() {
        if b.len() < p.orig.len() || b.len() > p.orig.len() + 4096 || !b.starts_with(p.orig) {
            continue;
        }
        let mut list = ACTIVE.lock().unwrap_or_else(|e| e.into_inner());
        list.retain(|t| t.address != address);
        if list.len() < 64 {
            list.push(Active { address, id, index, mode: 0 });
            eprintln!("EndminFP matched actor={} mesh={}", p.actor, index);
        }
        break;
    }
}

pub fn apply(actor: u32) -> u32 {
    static CONTROL: OnceLock<Mutex<Toggle>> = OnceLock::new();
    let Ok(mut toggle) = CONTROL.get_or_init(|| Mutex::new(Toggle::new())).try_lock() else {
        return 0;
    };
    let on = toggle.step();
    drop(toggle);
    let mut result = 0u32;
    let Ok(mut list) = ACTIVE.try_lock() else { return 0 };
    let selected = if ENABLE.load(Ordering::Relaxed) { actor } else { 0 };
    {
        let Ok(g) = super::STATE.try_lock() else { return 0 };
        list.retain(|t| {
            g.as_ref()
                .and_then(|s| s.current(t.address, t.id))
                .is_some_and(|p| !p.written && profiles()[t.index].orig.len() <= p.used)
        });
    }
    for t in list.iter_mut() {
        let p = &profiles()[t.index];
        let hide = selected == p.actor;
        let mode = if hide { 2 } else if p.actor == 2 && !on { 1 } else { 0 };
        if mode != t.mode {
            let data = match mode {
                2 => p.clipped,
                1 => p.bare,
                _ => &p.orig[p.at..p.at + p.clipped.len()],
            };
            if super::face_copy(t.address, t.id, data, p.at as u64) {
                t.mode = mode;
                eprintln!("EndminMask actor={} mesh={} mode={}", p.actor, t.index, mode);
            }
        }
        result |= 1 << t.index;
        if t.mode == 2 {
            result |= 1 << (t.index + 8);
        }
    }
    result
}
