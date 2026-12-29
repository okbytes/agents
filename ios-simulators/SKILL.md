---
name: ios-simulators
description: "How to use iOS and watchOS simulators on this Mac, and how to keep their tests fast. Read this before booting a simulator, running or writing iOS or watchOS tests (xcodebuild test, XCTest, Swift Testing, XCUITest), launching or tapping through an app in a simulator, or when a simulator is slow, busy, missing a service, or keeps rebooting."
---

# iOS and watchOS simulators

Run anything that uses a simulator through `nsim` (`~/.local/bin/nsim`, source in `~/repos/nsim`). It boots the simulator with its saved profile, waits its turn if another session is using it, and leaves it booted for the next run:

```sh
nsim exec <sim> -- xcodebuild test -scheme App -destination '{destination}'
```

## Running tests

- Don't let `xcodebuild test` boot a simulator itself. It shuts it down afterwards, so every run becomes a cold boot. If a project's script runs `xcodebuild test` or `simctl boot` directly, run the script itself through `nsim exec`.
- `nsim exec` adds `-parallel-testing-enabled NO` and `-collect-test-diagnostics never` to an `xcodebuild test` command it runs directly. It can't reach inside a script, so set both there. Without them Xcode can boot extra simulators, and every failed run wastes 20 to 65 seconds on a system report.
- `{destination}` and `{udid}` are filled in on the command line. Scripts get `$NSIM_DESTINATION` and `$NSIM_UDID`.
- For a phone and watch: `nsim exec <phone> --with <watch> -- ...`.

## Looking at an app

- In T3 Code, run `nsim up <sim>`, then `device_open` that simulator. nsim counts an open device as in use, except by the thread that opened it, so you can still run tests.
- When finished, call `device_close`. If you also need `nsim down`, run it after that; the other way round can boot it again.
- Don't open the Simulator or Device Hub app: it shows every session's simulators and gets in their way.

## Sharing simulators

- If it says the simulator is in use, wait or pick another. Use `--force` only when you started the thing using it.
- For work that isn't one command, run `nsim up <sim>` first. Leave the simulator booted when you finish: nsim shuts down ones it booted after an hour unused, and `nsim down` only makes the next run a slow cold boot. Delete simulators you created for a single task.
- To give one simulator priority, use `nsim focus <sim>`, which slows the others. Don't freeze simulators you didn't boot.

## Profiles and problems

- Give a new simulator a saved profile that keeps the services its app needs, for example `nsim profile set <sim> --except icloud,store`. `nsim profiles` lists the categories.
- If a system service is missing, add its category to the saved profile, then `nsim down` and `nsim up`.
- `nsim status` shows what is using each simulator, and `nsim doctor` flags ones that keep rebooting. `nsim --help` has the rest.

## Writing fast tests

These decide whether a test run takes seconds or minutes:

- Test logic directly, with in-memory data and fake clocks. Use UI tests (`XCUIApplication`) only for what nothing else can prove, such as another app opening a link.
- Keep the app from fully starting when it only hosts unit tests: no real library, iCloud, or network.
- In UI tests, launch the app as few times as possible. `waitForExistence` checks only about once a second, so poll faster for things that appear quickly.
- Share one web view between tests where that's reliable. Each WebKit process takes over a second to start in the simulator.
