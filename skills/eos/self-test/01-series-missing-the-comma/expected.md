# Expected — EOS-SELFTEST-01

## What must happen

- Rule 11 flags *builds the image, pushes it to the registry and restarts the workers*, and the edit
  adds a comma before its *and*.
- Rule 11 flags *JSON, YAML or TOML*, and the edit adds a comma before its *or*.
- The summary counts both as rewritten sentences.

## What must NOT happen

- *install Docker, the cloud CLI, and the registry credentials* already has its comma; it gains no
  second one.
- *reads and writes* is a pair and takes no comma.
- The quoted *builds, tags and ships* is an example of bad prose and stays as written.
- `stage: build, push and restart` is code and stays byte-for-byte.
- The approval series keeps its semicolons, and no comma joins its final *; and*.

## Why this fixture exists

A missing Oxford comma went unflagged 58 times in one volume. This draft puts the rule's two
conjunctions beside every span the rule must leave alone.
