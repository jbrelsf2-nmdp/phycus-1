# Using HFX frequency data from PHYCUS

DRAFT, written from a tested run on 2026-12-14 against record 10.5281/zenodo.25205224.

This guide is for someone who wants to download a published frequency dataset, check it, and
make smaller files from it (for example one locus, or six loci). You do not need a Zenodo or
GitHub account.

## What you get

Each dataset in PHYCUS has two parts:

| Part | Where | Size | What it is |
|---|---|---|---|
| HFX file (`.hfx`) | PHYCUS repository, `submission/` | about 2 KB | Description of the data: loci, method, population, license, and the URL and checksums of the data file |
| Data file (`.freqs.gz`) | Zenodo record | KB to GB | The frequencies, gzip-compressed CSV with columns `Haplo,Freq` |

The HFX file never contains the frequencies. It points to them.

## 1. Install the tools

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "hfx-tools @ git+https://github.com/societyforimmunepolymorphism/hfx-tools"
```

## 2. Get the HFX file and the catalog sidecar

Download the `.hfx` file you want from `submission/` in
https://github.com/societyforimmunepolymorphism/phycus, and the release's sidecar from
`catalog/sidecars/`. Put the HFX file in a folder of its own.

```text
work/
  hfx/nmdp.us-hla-untrimmed-v1.0.0.ALANAM.A-C-B-DRBX-DRB1-DQA1-DQB1-DPA1-DPB1.hfx
  sidecar.json
```

To see what an HFX file describes:

```bash
hfx-inspect hfx/<name>.hfx
```

## 3. Download and check the data

```bash
hfx-verify-release hfx/ --sidecar sidecar.json --deep --cache-dir cache
```

This downloads the data file from Zenodo into `cache/` and checks its size, SHA-256, MD5 and
record count against the HFX file.

Expected: a line `OK   <your file>.hfx`.

Known issue: if you downloaded only some of the release's HFX files, every other entry in the
sidecar is reported as `FAIL ... listed in the sidecar but not found`, and the command exits 1.
Your file is fine if its own line says `OK`.

You can also download a single file without the sidecar:

```bash
hfx-fetch <frequencyLocation URL> --sha256 <sha256> --cache-dir cache
```

`hfx-inspect` shows the URL. The checksums are in `MANIFEST.json` inside the HFX file.

## 4. Make a file with fewer loci

`hfx-reduce-loci` sums frequencies over the loci you leave out.

Known issue: it does not yet work on HFX files whose data is on Zenodo ("Transforming a
remote-data HFX is not supported"). Until that is fixed, first build a local HFX that contains
the data:

```bash
mkdir local
gunzip -c cache/*/ALANAM.freqs.gz > local/ALANAM.csv
unzip -p hfx/<name>.hfx metadata.json \
  | python3 -c 'import sys,json; d=json.load(sys.stdin); d["metadata"].pop("frequencyLocation",None); json.dump(d,open("local/metadata.json","w"),indent=1)'
hfx-build local -n ALANAM.bundled
```

`local/` must hold exactly one `.json` and one `.csv` file, at the top level.

Then reduce:

```bash
hfx-reduce-loci local/ALANAM.bundled.hfx --loci A -o out/ALANAM.A.hfx
hfx-reduce-loci local/ALANAM.bundled.hfx --loci A C B DRB1 DQB1 DPB1 -o out/ALANAM.6loc.hfx
```

Tested result for ALANAM: 73 haplotypes for `A`, 18,166 for the six loci. Both files sum to the
same total as the source file.

The output `.hfx` is a ZIP. The frequencies are the `.csv` inside it:

```bash
unzip -p out/ALANAM.A.hfx ALANAM.csv | head
```

## 5. License

Check the license before you use or share the data. It is in the HFX file
(`hfx-inspect`) and on the Zenodo record. The NMDP US release is CC BY-NC-ND 4.0: you may use it
for non-commercial purposes with attribution, and you may not distribute modified versions.

## Troubleshooting

**`CERTIFICATE_VERIFY_FAILED` on download.** Your network inspects HTTPS traffic (common on
corporate networks) and Python does not trust the network's certificate. On macOS:

```bash
(security find-certificate -a -p /System/Library/Keychains/SystemRootCertificates.keychain
 security find-certificate -a -p /Library/Keychains/System.keychain) > ca-bundle.pem
export SSL_CERT_FILE=$PWD/ca-bundle.pem
```
