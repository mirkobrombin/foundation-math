# math

The functions of real numbers that `reals` leaves out, for Foundation programs that draw, measure and
simulate.

- `Sin`, `Cos`, `Tan`, `Asin`, `Acos`, `Atan` and `Atan2` work with angles in radians. `Radians` and
  `Degrees` convert them.
- `Sinh`, `Cosh`, `Tanh` and their inverses `Asinh`, `Acosh` and `Atanh` are the hyperbolic ones.
- `Pow`, `Cbrt`, `Hypot`, `Exp2`, `ExpLess1`, `Log2`, `Log10` and `Log1Plus` raise and take back powers.
- `Gamma`, `LogGamma`, `Erf` and `Erfc` serve statistics.
- `Rest`, `Next` and `MulAdd` work on the last digits. `Pi`, `Tau` and `E` are the known numbers.

`Exp`, `Log`, `Sqrt`, rounding and writing are in `reals`. The functions are those of the C library, and
work on Linux.

## Use

```
dependency math ^0.1.0 registry foundation
```

```foundation
import math

fn distance(lat1 f64, lon1 f64, lat2 f64, lon2 f64) f64 {
    const high = math.Sin(math.Radians(lat2 - lat1) / 2.0)
    const wide = math.Sin(math.Radians(lon2 - lon1) / 2.0)
    const both = math.Cos(math.Radians(lat1)) * math.Cos(math.Radians(lat2))
    const part = high * high + both * wide * wide
    12742.0 * math.Asin(math.Pow(part, 0.5))
}
```

The tests compare 1560 results with those of `gen/main.py`, which computes the functions with 60 digits
from their series. They may differ by four units in the last place.

## License

MIT OR Apache-2.0.
