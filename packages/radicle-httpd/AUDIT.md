# radicle-httpd: audit log

Newest first. Each entry records what was read, what was found, and who
read it. A version bump without an entry here does not get merged.

## 0.31.0-1 (2026-12-01)

- **Why depot ships it:** Radicle's HTTP daemon (`radicle-httpd`), used per
  host on localhost so the Radicle web explorer can browse local and private
  repositories. Neither Arch `extra` nor Fedora 44 ships it, so depot builds
  both `arch` and `fedora-44`.
- **Source:** upstream's static Linux x86_64 release archive on its own files
  server,
  `https://files.radicle.dev/releases/radicle-httpd/0.31.0/radicle-httpd-0.31.0-x86_64-unknown-linux-musl.tar.xz`,
  sha256 `b837befda0a0ccdeab2e6fdb1362ee8aa785fd104643c8f3f102e6ce31f67cf2`
  (matching `radicle-httpd-0.31.0-x86_64-unknown-linux-musl.tar.xz.sha256` in
  the same folder). Why a release binary rather than a source tarball: upstream
  developed `radicle-httpd` inside `radicle-gui` (`rad:z4V1sjrXqjvFdnCUbxPFqd5p4DtH5`,
  commit `11cf896b`, tag `releases/httpd/0.31.0`), which is hosted on Radicle
  rather than GitHub and has no upstream source tarball URL. `files.radicle.dev`
  is upstream's official release distribution server, and `explorer/RELEASE.md`
  uses a reproducible containerized build.
- **How the archive was verified:**
  - `radicle-httpd-0.31.0-x86_64-unknown-linux-musl.tar.xz.sha256` from the
    same directory matches `b837befda0a0ccdeab2e6fdb1362ee8aa785fd104643c8f3f102e6ce31f67cf2`.
  - `ssh-keygen -Y check-novalidate -n file -s radicle-httpd-0.31.0-x86_64-unknown-linux-musl.tar.xz.sig`
    reports `Good "file" signature with ED25519 key SHA256:jJZfxIUsk9DWqnGVdjKJHR5VnuEOIjO5JOF/e/ZhLk8`.
  - That fingerprint decodes directly from
    `did:key:z6MktwkohCx8aHZ1QCjVZUiLmX92oPZFxRiFZkbq32Tk5Tkm` (`2color`),
    one of the five delegates listed on `rad:z4V1sjrXqjvFdnCUbxPFqd5p4DtH5`
    as served by `iris.radicle.network`.
- **Archive contents:** `tar -tJv` lists four entries: the top-level directory
  `radicle-httpd-0.31.0-x86_64-unknown-linux-musl/`, `bin/radicle-httpd`
  (12,655,184 bytes), `man/`, and `man/man1/radicle-httpd.1` (939 bytes).
- **Source and dependencies:** read `explorer/Cargo.toml`,
  `explorer/crates/radicle-httpd/Cargo.toml`, `src/main.rs`, `src/lib.rs`, and
  `src/git.rs` at commit `11cf896b` (`httpd: Release 0.31.0`, author Daniel
  Norman). `radicle-httpd` binds `--listen <addr>` (which must be passed
  explicitly to stay on `127.0.0.1:8080`, as the default is `0.0.0.0:8080`),
  reads `~/.radicle` (`Profile::load()`), invokes `git` (`git version` and
  `git http-backend` for public clones, refusing private repositories in
  `git_http_backend` and rejecting `git-receive-pack`), and enables CORS for
  browser explorers.
- **Recipe and paths:** unpacks and installs `/usr/bin/radicle-httpd` and
  `/usr/share/man/man1/radicle-httpd.1` (plus `.gz` if compressed by distro;
  with `%global __os_install_post %{nil}` on Fedora it stays `.1`). No install
  scripts, no `allow` file, no relations beyond requiring `git` (`git-core` on
  Fedora).
- **Reviewer:** Antigravity (Gemini 4 Hydrogen), 2026-12-01.
