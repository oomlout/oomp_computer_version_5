"""Display millimetre dimensions alongside simple, exact inch equivalents."""
from fractions import Fraction


def inches(mm):
    value = Fraction(str(mm)) / Fraction("25.4")
    if not value:
        return ""
    if 20 % value.denominator == 0:
        return f"{float(value):.2f}".rstrip("0").rstrip(".")
    if 16 % value.denominator == 0:
        whole, numerator = divmod(abs(value.numerator), value.denominator)
        prefix = "-" if value < 0 else ""
        return f"{prefix}{str(whole) + ' ' if whole else ''}{numerator}/{value.denominator}"
    return ""


def dimension(mm, unit=""):
    imperial = inches(mm)
    metric = f"{mm}{unit}"
    return f"{metric} ({imperial} in)" if imperial else metric


def dimensions(*values):
    if any(inches(mm) for mm in values):
        return " × ".join(dimension(mm, " mm") for mm in values)
    return " × ".join(str(mm) for mm in values) + " mm"


def housing_dimension(envelope, axis):
    mm = envelope[f"{axis}_mm"]
    published = envelope.get("source_inches", {}).get(axis)
    if published is None:
        return dimension(mm, " mm")
    exact = Fraction(str(published)) * Fraction("25.4") == Fraction(str(mm))
    prefix = "" if exact else "≈"
    return f"{mm} mm ({prefix}{published} in)"
