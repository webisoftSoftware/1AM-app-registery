# CFT builds

Submit changes to `cft/cft-builds.json` through a pull request against `main`. An approved merge authorizes the wallet registry importer to publish the catalog.

Each entry identifies its source archive and compiler, the wallet adapter that can execute the build, and an immutable directory under `https://prover.1am.xyz/v1/`. Review the generated ledger reader, witnesses, transaction execution and balance recovery against that bundled adapter. Changed execution or recovery semantics require a wallet release.

1. Compile the reviewed sources. Check the verifier, prover and binary ZKIR SHA-256 digests for all five player circuits.
2. Publish the immutable artifacts and verify their public downloads against the catalog.
3. Run `python3 cft/cft_schema.py cft/cft-builds.json` from the repository root. Request review from a maintainer familiar with the wallet adapter.
4. After merge and import, check the source revision and build entries at `https://api.1am.xyz/registry/cft-builds`.
