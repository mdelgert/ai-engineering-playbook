# Example: issue tracker

Python standard library only. CRUD, SQLite persistence, validation, status filter. **No authentication**: listens on 127.0.0.1 only. Fake data only.

```sh
python3 -m unittest          # tests
python3 app.py               # http://127.0.0.1:8000  (PORT, DB_PATH to override)
```

"Production" here is a release folder on your own machine:

```sh
./deploy.sh ~/tracker-prod 0.1.0
DB_PATH=~/tracker-prod/data/issues.db python3 ~/tracker-prod/current/app.py   # in its own terminal
python3 smoke.py http://127.0.0.1:8000 0.1.0             # read-only
python3 smoke.py http://127.0.0.1:8000 0.1.0 --write     # creates and removes one synthetic issue
python3 backup.py ~/tracker-prod/data/issues.db ~/tracker-prod/data/before-next.db
./deploy.sh ~/tracker-prod 0.1.0 --rollback              # rollback: name an OLD release, then restart
```

Stop and restart the server after every deploy or rollback. Rollback changes code only, never data.

Optional real-browser test (needs Node and Chrome). Use a port nothing else is on, so it can't write to your "production" data:

```sh
npm install --no-save --ignore-scripts playwright-core@1.66.1
d=$(mktemp -d)
DB_PATH="$d/e2e.db" PORT=8766 python3 app.py & pid=$!
sleep 1; kill -0 $pid && node e2e.mjs http://127.0.0.1:8766/   # stop if the server didn't start
kill $pid
```

## Actual results

Recorded 2026-12-22 on Linux, Python 3.14.10, Node 26.13.1, Google Chrome 159, playwright-core 1.66.1. Unit and browser tests were rerun on the app code of commit `af498ee`; CI reruns the unit tests on each push, not the browser test. The rehearsal below was run before the first commit, before the later header and argument checks.

```text
$ python3 -m unittest
Ran 11 tests in 6.033s
OK

$ node e2e.mjs http://127.0.0.1:8766/
PASS create
PASS edit and close
PASS delete with confirmation
PASS validation message shown
```

### Release rehearsal (actual)

`PREFIX` and `URL` stand for a temporary folder and a localhost address. Restarts between steps are omitted unless noted.

```text
$ ./deploy.sh PREFIX 0.1.0
current -> 0.1.0 (restart the server)
$ python3 smoke.py URL 0.1.0 --write
PASS health reports expected version
PASS main page renders
PASS synthetic issue created and readable
PASS synthetic issue removed
$ curl -d title=seed-issue -d status=open URL/issues      (one synthetic row)
$ python3 backup.py PREFIX/data/issues.db PREFIX/data/pre-0.2.0.db
backup ok, 1 issues
$ ./deploy.sh PREFIX 0.2.0
current -> 0.2.0 (restart the server)
$ python3 smoke.py URL 0.2.0   (server NOT restarted: must fail)
FAIL health reports expected version
[exit 1]
$ python3 smoke.py URL 0.2.0   (after restart)
PASS health reports expected version
PASS main page renders
$ ./deploy.sh PREFIX 0.1.0 --rollback
current -> 0.1.0 (restart the server)
$ python3 smoke.py URL 0.1.0
PASS health reports expected version
PASS main page renders
$ ./deploy.sh PREFIX 0.1.0   (overwrite attempt: must fail)
release 0.1.0 exists; releases are immutable
[exit 1]
```

After rollback the issue created before the upgrade was still visible.

**Not verified:** restoring from the backup into a running app, running as a system service, any other machine or OS, and concurrent load.
