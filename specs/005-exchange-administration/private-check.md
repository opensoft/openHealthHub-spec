# Private profile qualification

Use the approved local directory of six pinned bare repositories described in the [004 input layout](../004-exchange-api/quickstart.md). Run from the assembly root after the [entry checks](quickstart.md). With an already validated assembly, extract the Python block below to a temporary script outside Git and invoke `python -IB -u PATH_TO_SCRIPT PATH_TO_PEERS`. Use the approved builder. Do not send the private directory to hosted checks. The builder sees only the code directory. Private Git objects enter the disposable offline process on standard input. A successful run reports 1, 45 and 8 cases. Do not retain the input archive or individual results.

```python
from pathlib import Path
import subprocess,io,sys,tarfile,json
peer=Path(sys.argv[1]).resolve()
dest=Path('code').resolve()
sys.path.insert(0,str(dest/"ci"))
from exchange import pack
from delivery import launch
for repo,part in [("spec","contracts"),("code",".")]:
    assert not subprocess.check_output(["git","-C",repo,"diff","--name-only","HEAD","--",part])
    print(repo,subprocess.check_output(["git","-C",repo,"rev-parse","HEAD"],text=True).strip())
before=set(subprocess.check_output(["docker","image","ls","--quiet","--no-trunc","-a"],text=True).splitlines())
docker=(dest/"ci/Dockerfile").read_text()
runtime=docker[docker.index("FROM python:"):].splitlines()[0]
recipe=docker[:docker.index("FROM python:")]+"""RUN --network=none cargo build --locked --offline
"""+runtime+"""
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends git >/dev/null && rm -f /var/lib/apt/lists/*Packages*
COPY requirements-test.txt /
RUN python -m pip install --disable-pip-version-check --no-cache-dir --quiet -r /requirements-test.txt
COPY --from=build /build/target/debug/openhealthhub-profile /opt/profile
COPY ci/preflight.py /preflight.py
RUN --network=none test -x /usr/local/bin/python3 && ln -s /usr/local/bin/python3 /usr/bin/python3
USER 65534:65534
"""
proc=subprocess.run(["docker","build","-q","-f","-","."],input=recipe.encode(),capture_output=True,cwd=dest)
if proc.returncode:
    print(proc.stderr.decode(errors="replace")[-1000:])
    sys.exit(proc.returncode)
image=proc.stdout.decode().strip()
assert image.startswith("sha256:") and len(image)==71
try:
    probe=launch(image,["timeout","--signal=KILL","1s","sh","-ec","sleep 30 & echo ready && wait"],capture_output=True,timeout=35)
    assert probe.returncode==137 and probe.stdout.strip()==b"ready"
    print("One-second watchdog probe passed",flush=True)
    archive=io.BytesIO(pack(peer,Path('spec/contracts')))
    with tarfile.open(fileobj=archive,mode="a") as tar:
        for role,folder in [('spec','contracts'),('code','tests')]:
            for name in subprocess.check_output(['git','-C',role,'ls-files',folder],text=True).splitlines():
                p=Path(role)/name
                assert p.is_file() and not p.is_symlink()
                tar.add(p,arcname=p.as_posix())
        for name in ["code/route-authorization/test_isolated.py","code/route-authorization/isolated.py"]:
            tar.add(name,arcname=name)
    assert len(archive.getvalue())<64*1024*1024
    script="""umask 077
    python3 -IB /preflight.py
    mkdir /tmp/ohh
    cd /tmp/ohh
    tar -xf - --no-same-owner
    for name in openChart openPractice;do
        mkdir -p "peers/$name/refs" "peers/$name/code/refs" "peers/$name/spec/refs"
    done
    python3 -B code/route-authorization/test_isolated.py
    python3 -B code/tests/qualify.py --peers /tmp/ohh/peers --contracts spec/contracts --profile /opt/profile"""
    proc=launch(image,["timeout","--signal=KILL","300s","sh","-ec",script],input=archive.getvalue(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=330)
    out=proc.stdout.decode(errors="replace")
    for line in out.splitlines():
        if line.startswith(("Ran ","Verified ","Loopback ","OK")):print(line[:145])
    if proc.returncode!=0:
        print("Peer test runner failed",proc.returncode)
        sys.exit(proc.returncode)
    assert "Ran 45 tests" in out and "Ran 8 tests" in out and "Ran 1 test " in out
finally:
    if image not in before:
        tags=json.loads(subprocess.check_output(["docker","image","inspect",image]))[0]
        if tags["Id"]==image and not tags["RepoTags"] and not tags["RepoDigests"]:
            subprocess.run(["docker","image","rm","--no-prune",image],check=True,stdout=subprocess.DEVNULL)
```
