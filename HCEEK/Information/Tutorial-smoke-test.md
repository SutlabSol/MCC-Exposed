# Halo CE tutorial smoke test

The Steam installation supplied the binaries, built-in tutorial scenario and its tags. Tool and Standalone were run in an isolated working folder with copies of the tags and runtime files.

| Path tested | Observation |
| --- | --- |
| Tool cache build | The classic cache build completed. The transcript logs 2,343 serialized tags and records the final map size and SHA-256. |
| Standalone tag load | The executable initialized part of its game state, then stopped at saved-game file initialization with Windows error 5. Retrying with an isolated profile path reproduced the error. Scenario startup could therefore not be verified in this environment. |

The transcript filenames are `tutorial-cache-build.txt` and `tutorial-tag-test.txt`. The cache probe did not replace any MCC game map.
