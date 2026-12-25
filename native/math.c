#define _GNU_SOURCE
#include <math.h>

double math_sin(double value) {
    return sin(value);
}

double math_cos(double value) {
    return cos(value);
}

double math_tan(double value) {
    return tan(value);
}

double math_asin(double value) {
    return asin(value);
}

double math_acos(double value) {
    return acos(value);
}

double math_atan(double value) {
    return atan(value);
}

double math_sinh(double value) {
    return sinh(value);
}

double math_cosh(double value) {
    return cosh(value);
}

double math_tanh(double value) {
    return tanh(value);
}

double math_asinh(double value) {
    return asinh(value);
}

double math_acosh(double value) {
    return acosh(value);
}

double math_atanh(double value) {
    return atanh(value);
}

double math_exp2(double value) {
    return exp2(value);
}

double math_exp_less_1(double value) {
    return expm1(value);
}

double math_log2(double value) {
    return log2(value);
}

double math_log10(double value) {
    return log10(value);
}

double math_log_1_plus(double value) {
    return log1p(value);
}

/* The root of the C library may be off in the last place even for whole roots.
   One step of Newton, with the exact difference, puts that right. */
double math_cbrt(double value) {
    double root = cbrt(value);
    double size = fabs(value);
    if (!(size > 1e-290 && size < 1e300)) {
        return root;
    }
    double square = root * root;
    double lost = fma(root, root, -square);
    double over = fma(square, root, -value) + lost * root;
    return root - over / (3.0 * square);
}

double math_gamma(double value) {
    return tgamma(value);
}

double math_log_gamma(double value) {
    int sign;
    return lgamma_r(value, &sign);
}

double math_erf(double value) {
    return erf(value);
}

double math_erfc(double value) {
    return erfc(value);
}

double math_atan2(double y, double x) {
    return atan2(y, x);
}

double math_pow(double base, double power) {
    return pow(base, power);
}

double math_hypot(double left, double right) {
    return hypot(left, right);
}

double math_rest(double value, double by) {
    return fmod(value, by);
}

double math_next(double value, double towards) {
    return nextafter(value, towards);
}

double math_mul_add(double left, double right, double add) {
    return fma(left, right, add);
}
