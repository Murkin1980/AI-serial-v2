from google.colab import drive
import hashlib, os, pathlib, secrets
drive.mount('/content/drive')
drive_root=pathlib.Path('/content/drive/MyDrive')
if not os.path.ismount('/content/drive') or not drive_root.is_dir():
    raise RuntimeError('Drive is not mounted; refusing local fallback.')
target=drive_root/'AI-Serial-Colab-CP03B-R1'
target.mkdir(exist_ok=True)
token=secrets.token_bytes(64)
probe=target/('drive-probe-'+secrets.token_hex(6)+'.bin')
with probe.open('xb') as f:
    f.write(token)
    f.flush()
    os.fsync(f.fileno())
probe_digest=hashlib.sha256(probe.read_bytes()).hexdigest()
assert probe_digest==hashlib.sha256(token).hexdigest(), 'Drive probe mismatch'
print('DRIVE_PROBE_PASS',str(probe),probe_digest,flush=True)
