@AGENTS.md

## Claude Code

- Run the unit suite after every change; integration tests are opt-in and network-touching, so
  only run them when the change touches a provider.
- Do not work around a blocked edit or command; report it.
- Personal overrides go in `CLAUDE.local.md` (git-ignored).
