# HJC-070 — Durable streaming ancestry

ROOT0 · .dlw

Actual Python stream.py execution: 12/12 assertions. Reads HJC-069 archive one segment at a time, 524 records, nine byte-identical segments, pending buffer peak 64, live deque 32. Head 59caf3d09110ca0a50ebd2fd86576f9213b354c2c5c6f0060e10ceb92dca7cd2. Temporary write, file fsync, exclusive hard-link publication, directory fsync, temporary unlink. Injected prepublication partial write remains unpublished; new Archive recovers sealed 64-record prefix, original writer retries retained pending row and publishes 65th record; restart sees new head. This is an offline component, not live socket integration. Pending records are volatile across process death; no persistent input journal, post-publication fault recovery, external pinned highwater, power-loss testing or total RSS bound. Single writer assumed. Rust and Pages not updated. HJC-039 HOLD. Next durable pending spool and live service integration. Report only.
