# Weighted time-profile diagnostic utility

The utility `weighted_time_profile_diagnostic.py` evaluates the necessary inequality derived in `ENSTROPHY_WEIGHTED_TIME_STRAIN_BOUNDS.md` from time-resolved profile summaries.

## Input format

A CSV file must contain:

- `B`: instantaneous enstrophy \(\|\Omega(s)\|_2^2\), strictly positive.
- `A`: instantaneous enstrophy dissipation \(\|\nabla\Omega(s)\|_2^2\), nonnegative.
- `D`: instantaneous integrated principal-strain alignment defect, nonnegative.
- `H`: instantaneous enstrophy in the superlevel set \(\{\lambda_{\max}(S)>c\}\), nonnegative.
- `dt`: optional positive quadrature weight; defaults to one.

All entries may be integers, decimals, or rational strings such as `3/8`. The implementation uses exact `Fraction` arithmetic on the supplied samples.

## Example

```csv
B,A,D,H,dt
1,2,1/10,1,1
4,1,1/5,1,1
```

Run the unweighted and inverse-enstrophy-weighted checks:

```bash
python3 research/weighted_time_profile_diagnostic.py samples.csv --nu 1 --threshold 1/4 --strain-cap 3 --weight-power 0
python3 research/weighted_time_profile_diagnostic.py samples.csv --nu 1 --threshold 1/4 --strain-cap 3 --weight-power 1
```

The weight power selects \(w(B)=B^{-q}\). Power zero is the ordinary average; power one uses the inverse-enstrophy weight. The JSON output reports the weighted superlevel fraction, the necessary lower bound, and the exact rational residual.

## Interpretation and limitations

A negative residual means the supplied sampled/quadrature data violate the necessary inequality for the stated parameters. It does not by itself prove that a continuous profile is impossible: quadrature, interpolation, spatial truncation, and cap errors must be enclosed rigorously.

A nonnegative residual is only a consistency check, not a proof that the PDE profile exists or that the blow-up construction is valid. The script does not compute \(A,B,D,H\), certify the global strain cap, or control spatial tails. Those inputs must come from a separate validated profile computation.
