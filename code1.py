import streamlit as st
import sympy as sp
import math

st.set_page_config(page_title="NM STUDIO",layout="wide")

st.title(":green[NM] STUDIO")
st.caption("Numerical Methods Calculation Studio")

st.subheader("Choose Your Method")

st.write("**:green[1. Method 1]** - Simpson's :blue[1/3] and :blue[3/8] Rule")
st.write("**:green[2. Method 2]** - Trapezoidal & Weddle's Rule")
st.write("**:green[3. Method 3]** - Newton Interpolation (Forward & Backward)")

methods = [
    "Method 1",
    "Method 2",
    "Method 3"
]

pick = st.selectbox("Select a method", methods)

if pick == "Method 1":

    st.header("Simpson's 1/3 and 3/8 Rule")

    rule = st.radio(
        "Select Rule",
        ["Simpson's 1/3 Rule", "Simpson's 3/8 Rule"],
        horizontal=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Enter a", value=0.0)

    with col2:
        b = st.number_input("Enter b", value=1.0)

    with col3:
        n = st.number_input("Enter n", value=6, step=1)

    equation = st.text_input(
        "Enter the equation",
        value="x**2 + 2*x + 1"
    )

    if st.button("Calculate", type="primary"):

        try:
            x_symbol = sp.symbols('x')
            expr = sp.sympify(equation)
            g = sp.lambdify(x_symbol, expr, 'math')

            def f(x):
                return g(x)

            if a >= b:
                st.error("b must be greater than a")

            elif n <= 0:
                st.error("n must be positive")

            elif rule == "Simpson's 1/3 Rule" and n % 2 != 0:
                st.error("n must be even")

            elif rule == "Simpson's 3/8 Rule" and n % 3 != 0:
                st.error("n must be divisible by 3")

            else:
                n = int(n)
                h = (b - a) / n
                total = 0
                table = []

                st.subheader("Equation Preview")
                st.latex("f(x) = " + sp.latex(expr))

                for i in range(n + 1):

                    x = a + i * h
                    y = f(x)

                    table.append({
                        "i": i,
                        "x": f"{x:.4f}",
                        "y = f(x)": f"{y:.6f}"
                    })

                    if i == 0 or i == n:
                        total += y

                    elif rule == "Simpson's 1/3 Rule":

                        if i % 2 == 1:
                            total += 4 * y
                        else:
                            total += 2 * y

                    else:

                        if i % 3 == 0:
                            total += 2 * y
                        else:
                            total += 3 * y

                if rule == "Simpson's 1/3 Rule":
                    result = (h / 3) * total
                else:
                    result = (3 * h / 8) * total

                st.subheader("Calculation Table")
                st.table(table)

                st.subheader("Calculation Summary")

                col1, col2, col3 = st.columns(3)

                col1.metric("Lower Limit", f"{a:g}")
                col2.metric("Upper Limit", f"{b:g}")
                col3.metric("Step Size (h)", f"{h:.6f}")

                st.subheader("Final Result")
                st.success(f"Integral ≈ {result:.8f}")

        except Exception as e:
            st.error(f"Error: {e}")

elif pick == "Method 2":

    st.header("Trapezoidal & Weddle's Rule")

    rule = st.radio(
        "Select Rule",
        ["Trapezoidal Rule", "Weddle's Rule"],
        horizontal=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        a = st.number_input("Enter a", value=0.0)

    with col2:
        b = st.number_input("Enter b", value=6.0)

    with col3:
        n = st.number_input("Enter n", value=6, step=1)

    equation = st.text_input(
        "Enter the equation",
        value="1/(1+x**2)"
    )

    if st.button("Calculate", type="primary"):

        try:
            x_symbol = sp.symbols('x')
            expr = sp.sympify(equation)
            g = sp.lambdify(x_symbol, expr, 'math')

            def f(x):
                return g(x)

            if a >= b:
                st.error("b must be greater than a")

            elif n <= 0:
                st.error("n must be positive")

            elif rule == "Weddle's Rule" and n % 6 != 0:
                st.error("n must be divisible by 6")

            else:
                n = int(n)
                h = (b - a) / n
                total = 0
                table = []

                st.subheader("Equation Preview")
                st.latex("f(x) = " + sp.latex(expr))

                for i in range(n + 1):

                    x = a + i * h
                    y = f(x)

                    table.append({
                        "i": i,
                        "x": f"{x:.4f}",
                        "y = f(x)": f"{y:.6f}"
                    })

                    if rule == "Trapezoidal Rule":

                        if i == 0 or i == n:
                            total += y
                        else:
                            total += 2 * y

                    else:

                        if i == 0 or i == n:
                            total += y

                        elif i % 6 == 3:
                            total += 6 * y

                        elif i % 2 == 1:
                            total += 5 * y

                        else:
                            total += y

                if rule == "Trapezoidal Rule":
                    result = (h / 2) * total
                else:
                    result = (3 * h / 10) * total

                st.subheader("Calculation Table")
                st.table(table)

                st.subheader("Calculation Summary")

                col1, col2, col3 = st.columns(3)

                col1.metric("Lower Limit", f"{a:g}")
                col2.metric("Upper Limit", f"{b:g}")
                col3.metric("Step Size (h)", f"{h:.6f}")

                st.subheader("Final Result")
                st.success(f"Integral ≈ {result:.8f}")

        except Exception as e:
            st.error(f"Error: {e}")

elif pick == "Method 3":

    st.header("Newton Interpolation")

    rule = st.radio(
        "Select Method",
        ["Newton Forward", "Newton Backward"],
        horizontal=True
    )

    n = st.number_input(
        "Number of Data Points",
        min_value=2,
        value=6,
        step=1
    )

    X = []
    Y = []

    st.subheader("Enter Data Points")

    for i in range(int(n)):

        col1, col2 = st.columns(2)

        with col1:
            x_value = st.number_input(
                f"X{i+1}",
                value=float(i+1),
                key=f"x{i}"
            )

        with col2:
            y_value = st.number_input(
                f"Y{i+1}",
                value=float((i+1)**3),
                key=f"y{i}"
            )

        X.append(x_value)
        Y.append(y_value)

    target = st.number_input("Enter the value of x", value=1.2)

    if st.button("Calculate", type="primary"):

        try:
            h = X[1] - X[0]

            if h == 0:
                st.error("Invalid X values")

            elif any(
                abs((X[i] - X[i-1]) - h) > 0.0000001
                for i in range(1, len(X))
            ):
                st.error("X values must be equally spaced")

            else:

                diff = [Y.copy()]

                for i in range(1, int(n)):

                    row = []

                    for j in range(int(n)-i):
                        row.append(diff[i-1][j+1] - diff[i-1][j])

                    diff.append(row)

                st.subheader("Difference Table")

                for i in range(int(n)):
                    st.write(f"Difference {i}: {diff[i]}")

                if rule == "Newton Forward":

                    u = (target - X[0]) / h
                    result = Y[0]
                    product = 1

                    for i in range(1, int(n)):

                        product *= (u - i + 1)

                        result += product * diff[i][0] / math.factorial(i)

                else:

                    u = (target - X[-1]) / h
                    result = Y[-1]
                    product = 1

                    for i in range(1, int(n)):

                        product *= (u + i - 1)

                        result += product * diff[i][-1] / math.factorial(i)

                st.subheader("Calculation Summary")

                col1, col2, col3 = st.columns(3)

                col1.metric("Step Size (h)", f"{h:.6f}")
                col2.metric("Target X", f"{target:g}")
                col3.metric("U Value", f"{u:.6f}")

                st.subheader("Final Result")
                st.success(f"Interpolated Value ≈ {result:.8f}")

        except Exception as e:
            st.error(f"Error: {e}")

st.caption(":green[NM] STUDIO | By: Nahin Ur Roshid Durjoy, A.M. Foyzul Islam Sadi & Rakib Ahmed Sami | 2026")
