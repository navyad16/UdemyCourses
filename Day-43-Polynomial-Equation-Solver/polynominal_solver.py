import numpy as np
from collections import Counter

def parse_polynominal(poly):
    # Clean and normalize
    poly = poly.replace(" ", "").replace("-", "+-")
    terms = poly.split("+")
    coefficients = []

    for term in terms:
        if term == "":
            continue

        if 'x' in term:
            # Handle powers, e.g., 3x^2
            if '^' in term:
                coeff, power = term.split('x^')
                if coeff in ("", "+"):
                    coeff = 1
                elif coeff == "-":
                    coeff = -1
                coefficients.append((int(coeff), int(power)))
            else:
                # Handle simple x terms (like "2x" or "-x")
                coeff = term.split("x")[0]
                if coeff in ("", "+"):
                    coeff = 1
                elif coeff == "-":
                    coeff = -1
                power = 1
                coefficients.append((int(coeff), power))
        else:
            # Constant term (no x)
            coefficients.append((int(term), 0))

    # Build coefficient list (highest degree first)
    degree = max(power for _, power in coefficients)
    poly_list = [0] * (degree + 1)
    for coeff, power in coefficients:
        poly_list[-(power + 1)] = coeff

    return poly_list

def find_roots(coeffcients):
    roots=np.roots(coeffcients)
    return roots

def display_roots(roots):
    # Round to 3 decimals for clarity
    rounded_roots = [complex(round(r.real, 3), round(r.imag, 3)) for r in roots]

    # Count duplicates
    counts = Counter(rounded_roots)

    print("\nRoots of the polynomial:")
    for r, count in counts.items():
        if abs(r.imag) < 1e-6:  # Real root
            if count == 1:
                print(f"  x = {r.real}")
            else:
                print(f"  x = {r.real}  ({count}-fold root)")
        else:  # Complex root
            if count == 1:
                print(f"  x = {r}")
            else:
                print(f"  x = {r}  ({count}-fold root)")
    print()


def main():
    print("Polynomonial Equation Solver")

    while True:
        poly_str=input("Enter a polynominal equation (e.g.:3x^2+2x-5):")
        coefficients=parse_polynominal(poly_str)
        roots=find_roots(coefficients)
        display_roots(roots)

        print("The roots of the polynominals are:",roots)
        cont=input("Do you want to solve another polynominal? (yes/no):")

        if cont.lower()=="yes":
            continue
        elif cont.lower()=="no":
            break
        else:
            print("Invalid choie")
            exit
            
if __name__=="__main__":
    main()