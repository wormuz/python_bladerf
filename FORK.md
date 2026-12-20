# wormuz/python_bladerf fork

Python bindings for the wormuz/bladeRF libbladeRF fork. Wraps the fork-only API (quick tune slot reservation, RX sync discard, RX spatial FIR, NIOS diagnostics).

## Branches

- `main`: fix: rename gain_loader_row_callback_us to gain_loader_arbiter_us (match libbladeRF.h after 7032f68d)
- `rx-discard`: pybladerf_sync_rx_discard: drain RX sync without copying (fork libbladeRF bladerf_sync_rx_discard)
- `fix/libbladerf-2.6.0-formats`: Update format enum for libbladeRF 2.6.0 and fix bytes-per-sample
- `fix/tx-sync-invalidated-after-disable`: pyi: quick tune slot reservation docs
