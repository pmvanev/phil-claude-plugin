# Deploying the reporting service

The deploy script builds the image, pushes it to the registry and restarts the workers.
It reads its settings from JSON, YAML or TOML, whichever file it finds first.
Before the first run, install Docker, the cloud CLI, and the registry credentials.

The script reads and writes only the deploy directory.
It logs `stage: build, push and restart` as it starts.
An early draft of this page said "builds, tags and ships", and readers asked where the restart went.

Three people approve a release: the author, who wrote the change; the reviewer, who read it; and the owner, who ships it.
