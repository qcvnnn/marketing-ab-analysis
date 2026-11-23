"""Approximate sample size for balanced, equal-size store clusters."""
import argparse
import math

from src.statistics import planned_power, required_sample


def plan_stores(customers_per_store, icc, baseline=0.02, mde=0.005,
                power=0.8, alpha=0.05):
    if type(customers_per_store) is not int or customers_per_store < 1:
        raise ValueError("Customers per store must be a positive integer")
    if not 0 <= icc < 1:
        raise ValueError("ICC must be in [0, 1)")
    if not math.isfinite(mde) or mde <= 0:
        raise ValueError("MDE must be positive")
    independent = required_sample(p0=baseline, delta=mde, power=power, alpha=alpha)
    design_effect = 1 + (customers_per_store - 1) * icc
    stores = math.ceil(independent["control_users"] * design_effect / customers_per_store)
    customers = stores * customers_per_store
    return {
        "design_effect": design_effect,
        "stores_per_arm": stores,
        "customers_per_arm": customers,
        "approximate_power": planned_power(customers / design_effect, baseline, mde, alpha=alpha),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--customers-per-store", type=int, default=500)
    parser.add_argument("--icc", type=float, nargs="+", default=[0, 0.005, 0.01, 0.02])
    parser.add_argument("--baseline", type=float, default=0.02)
    parser.add_argument("--mde", type=float, default=0.005)
    parser.add_argument("--power", type=float, default=0.8)
    parser.add_argument("--alpha", type=float, default=0.05)
    args = parser.parse_args()

    print("ICC     Design effect   Stores/arm   Customers/arm   Approx. power")
    for icc in args.icc:
        try:
            plan = plan_stores(args.customers_per_store, icc, args.baseline,
                               args.mde, args.power, args.alpha)
        except ValueError as error:
            parser.error(str(error))
        print(f"{icc:6.3f}  {plan['design_effect']:13.3f}  "
              f"{plan['stores_per_arm']:11d}  {plan['customers_per_arm']:14d}  "
              f"{plan['approximate_power']:12.1%}")


if __name__ == "__main__":
    main()
