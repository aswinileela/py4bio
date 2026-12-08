"""Module 7: NumPy & Data Visualization with Seaborn (mirrors Colab Python_7)."""


def _ex(title, code, note=""):
    return {"title": title, "code": code.strip("\n") + "\n", "note": note}


def _q(n, title, question, starter, check, expected, desc, hints, solution, topic):
    return {
        "id": "m7_e%d" % n, "title": title, "question": question,
        "starter_code": starter.strip("\n") + "\n", "check_type": check,
        "expected_output": expected, "expected_description": desc,
        "hints": hints, "solution": solution.strip("\n") + "\n", "topic": topic,
    }


_MOD = [
    # ---- 13.2 shapes
    _q(1, "Numpy Exercise 1: Reshape a 3D array",
       "Create a 3D array of shape `(3, 4, 5)` (use `np.arange(60)`) and then reshape it into `(5, 4, 3)`. "
       "Print the shape of the reshaped array.",
       "import numpy as np\n\n# Write your code below\n",
       "exact", "(5, 4, 3)", "Prints only (5, 4, 3)",
       ["`np.arange(60)` has 60 values; `.reshape(3, 4, 5)` makes the 3D array.",
        "Call `.reshape(...)` again with the new shape (3*4*5 = 5*4*3 = 60), then print the `.shape` attribute."],
       "import numpy as np\n\na = np.arange(60).reshape(3, 4, 5)\nb = a.reshape(5, 4, 3)\nprint(b.shape)",
       "NumPy shapes"),
    _q(2, "Numpy Exercise 2: Row maximum of a random array",
       "Create a 2D array `arr` of shape `(3, 3)` filled with random values (the starter code already sets "
       "`np.random.seed(0)` so results are repeatable). Find the maximum of each **row** (store it in `row_max`), round it to 3 decimals with `np.round` and print it.",
       "import numpy as np\nnp.random.seed(0)\n\n# Write your code below\n",
       "contains", "[0.715 0.646 0.964]", "Prints [0.715 0.646 0.964] (one maximum per row)",
       ["`np.random.random((3, 3))` creates the array.",
        "`arr.max(axis=...)` gives one maximum per row or per column; axis 1 runs across the columns. Finish with `np.round(row_max, 3)` inside `print`."],
       "import numpy as np\nnp.random.seed(0)\n\narr = np.random.random((3, 3))\nrow_max = arr.max(axis=1)\nprint(np.round(row_max, 3))",
       "NumPy axes"),
    # ---- 13.3 indexing
    _q(3, "Numpy Exercise 3: Modify elements",
       "Modify the array `modify_me` below: add 2 to the value in the 2nd row, 2nd column, then subtract 3 from the "
       "value in the 1st row, 3rd column. Finally print the whole array.",
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\n\n# Write your code below\n",
       "exact", "[[1 2 0]\n [4 7 6]\n [7 8 9]]", "[[1 2 0] [4 7 6] [7 8 9]]",
       ["Indices start at 0: the 2nd row, 2nd column is `modify_me[1, 1]`.",
        "Use `+=` and `-=` on single elements, e.g. `modify_me[1, 1] += ...`; the 1st row, 3rd column is `[0, 2]`. Then `print(modify_me)`."],
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\nmodify_me[1, 1] += 2\nmodify_me[0, 2] -= 3\nprint(modify_me)",
       "NumPy indexing"),
    _q(4, "Numpy Exercise 4: Extract a column",
       "Extract the 2nd column of the 2D array `modify_me` below and print it.",
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\n\n# Write your code here\n",
       "exact", "[2 5 8]", "[2 5 8]",
       ["Use a slice for all rows: `[:, ...]`.", "The 2nd column has index 1, so the slice is `[:, 1]` after the array name."],
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\nprint(modify_me[:, 1])",
       "NumPy slicing"),
    _q(5, "Numpy Exercise 5: Integer array indexing",
       "Using integer array indexing (two lists of indices), pick the 1st element of row 1, the 2nd element of row 2 and the 3rd element of row 3 "
       "(the diagonal) of the 2D array `modify_me` below. Print the result.",
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\n\n# Write your code here\n",
       "exact", "[1 5 9]", "[1 5 9]",
       ["Pass two lists: one with the row indices and one with the column indices.",
        "The first list holds the row indices and the second the column indices: `modify_me[[rows...], [columns...]]`."],
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\nprint(modify_me[[0, 1, 2], [0, 1, 2]])",
       "NumPy indexing"),
    _q(6, "Numpy Exercise 6: Mutate with integer indexing",
       "In the 2D array `modify_me` below, add 5 to the 1st element of row 1, the 2nd element of row 2 and the 3rd element of row 3 (the diagonal), then print the whole array.",
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\n\n# Write your code here\n",
       "exact", "[[ 6  2  3]\n [ 4 10  6]\n [ 7  8 14]]", "[[6 2 3] [4 10 6] [7 8 14]]",
       ["Use `np.arange(3)` for the rows and `np.array([0, 1, 2])` for the columns.",
        "Index with the row numbers and column numbers together, then use `+= 5` on that selection."],
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\nmodify_me[np.arange(3), np.array([0, 1, 2])] += 5\nprint(modify_me)",
       "NumPy indexing"),
    _q(7, "Numpy Exercise 7: Boolean indexing",
       "Print the 1D array of all numbers in the 2D array `modify_me` below that are greater than 2 **and** less than 9.",
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\n\n# Write your code here\n",
       "exact", "[3 4 5 6 7 8]", "[3 4 5 6 7 8]",
       ["Combine two conditions with `&`, each in parentheses.",
        "Put each condition in its own parentheses, join them with `&`, and use the result inside `modify_me[...]`."],
       "import numpy as np\n\nmodify_me = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])\nprint(modify_me[(modify_me > 2) & (modify_me < 9)])",
       "NumPy boolean indexing"),
    # ---- 13.4 operations
    _q(8, "Numpy Exercise 8: Element-wise operations",
       "There are three arrays: `a`, `b` and `c`. Print the result of the element-wise operation `a * b - c` (each element multiplied by the matching element, then the matching element of `c` subtracted).",
       "import numpy as np\n\na = np.array([[6, 4], [2, 4]])\nb = np.array([[1, 3], [8, 6]])\nc = np.array([[2, 2], [9, 3]])\n\n# Write your code below\n",
       "exact", "[[ 4 10]\n [ 7 21]]", "[[4 10] [7 21]]",
       ["`*` between arrays is element-wise.", "Just write the expression with the array names and print it."],
       "import numpy as np\n\na = np.array([[6, 4], [2, 4]])\nb = np.array([[1, 3], [8, 6]])\nc = np.array([[2, 2], [9, 3]])\nprint(a * b - c)",
       "NumPy operations"),
    _q(9, "Numpy Exercise 9: Matrix multiplication",
       "With the same arrays, print the result of (matrix product of `a` and `b`) minus `c`. The matrix product is *not* the element-wise `*`; use `np.dot` or `@`.",
       "import numpy as np\n\na = np.array([[6, 4], [2, 4]])\nb = np.array([[1, 3], [8, 6]])\nc = np.array([[2, 2], [9, 3]])\n\n# Write your code below\n",
       "exact", "[[36 40]\n [25 27]]", "[[36 40] [25 27]]",
       ["Use `np.dot(a, b)` (or `a @ b`) for matrix multiplication.", "Subtract `c` from the product, and print the result."],
       "import numpy as np\n\na = np.array([[6, 4], [2, 4]])\nb = np.array([[1, 3], [8, 6]])\nc = np.array([[2, 2], [9, 3]])\nprint(np.dot(a, b) - c)",
       "NumPy dot product"),
    # ---- 13.6 broadcasting
    _q(10, "Numpy Exercise 10: Broadcasting",
       "Add the transpose of matrix `b` (`b.T`, shape `(3, 4)`) to vector `a` (shape `(3,)`) using broadcasting. "
       "Broadcasting lines shapes up from the right, so `a` of shape `(3,)` would be matched against the 4 columns and fail. First reshape `a` into a column of shape `(3, 1)`. Print the result (a 3 x 4 array).",
       "import numpy as np\n\na = np.array([4, 5, 6])\nb = np.array([[2, 6, 2], [4, 2, 4], [1, 9, 8], [2, 2, 4]])\n\n# Write your code below\n",
       "exact", "[[ 6  8  5  6]\n [11  7 14  7]\n [ 8 10 14 10]]", "3x4 matrix b.T + column a",
       ["`a.reshape(3, 1)` turns it into a column vector.", "Add `b.T` and the reshaped `a`, then print."],
       "import numpy as np\n\na = np.array([4, 5, 6])\nb = np.array([[2, 6, 2], [4, 2, 4], [1, 9, 8], [2, 2, 4]])\nprint(b.T + a.reshape(3, 1))",
       "NumPy broadcasting"),
    # ---- 13.7 exercises
    _q(11, "Numpy Exercise 11: A 3D array",
       "Create a 3D array `arr` of shape `(2, 2, 2)` containing the 8 values 0 to 7 (`np.arange(8).reshape(2, 2, 2)`). "
       "Use two separate `print` calls: first print the single element at position `[1, 0, 1]`, then print the slice `arr[0]` (a 2 x 2 array).",
       "import numpy as np\n\n# Write your code below\n",
       "exact", "5\n[[0 1]\n [2 3]]", "Prints 5, then the slice [[0 1] [2 3]]",
       ["Create the array with `np.arange(8).reshape(2, 2, 2)`.",
        "Use three indices for one element (one per dimension); `arr[0]` with a single index gives a 2 x 2 slice."],
       "import numpy as np\n\narr = np.arange(8).reshape(2, 2, 2)\nprint(arr[1, 0, 1])\nprint(arr[0])",
       "NumPy 3D arrays"),
    _q(12, "Numpy Exercise 12: Mean of the iris features",
       "The iris measurements (150 flowers x 4 features: sepal length, sepal width, petal length, petal width) are loaded into `X`. "
       "Compute the mean of each feature (each column) using the `axis` argument of `np.mean`, round to 3 decimals with `np.round`, and print it. "
       "The result should be an array of size 4.",
       "import numpy as np\nimport pandas as pd\n\nX = pd.read_csv(\"m7_iris.csv\").iloc[:, :4].to_numpy()\n\n# Compute the 4 column means (rounded to 3 decimals) and print them\n",
       "contains", "[5.843 3.057 3.758 1.199]", "[5.843 3.057 3.758 1.199]",
       ["Each column is a feature, so average down the rows: axis=0.",
        "Pass `axis=0` to `np.mean`, wrap the result in `np.round(..., 3)` and print it."],
       "import numpy as np\nimport pandas as pd\n\nX = pd.read_csv(\"m7_iris.csv\").iloc[:, :4].to_numpy()\nprint(np.round(np.mean(X, axis=0), 3))",
       "NumPy mean axis"),
    # ---- 14.4 seaborn
    _q(13, "Seaborn Exercise 1: Barplot of survivors by sex",
       "The titanic table is loaded as `data` (`survived` is 1 if the passenger survived, 0 if not). Plot a barplot showing the titanic survivors according to sex "
       "(`x=\"sex\"`, `y=\"survived\"`). Then print the survival rate of women (the mean of `survived` for rows where `sex` is `\"female\"`), rounded to 3 decimals.",
       "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_titanic.csv\")\n\n# Write your code below\n",
       "number", "0.742", "Plot + prints 0.742",
       ["`sns.barplot(...)` with `x`, `y` and `data` arguments draws the plot.",
        "The bar height is the mean of `survived`. Filter the rows with `data[data[\"sex\"] == \"female\"]`, take the `\"survived\"` column, then `.mean()` and `round(..., 3)`."],
       "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_titanic.csv\")\nsns.barplot(x=\"sex\", y=\"survived\", data=data)\nprint(round(data[data[\"sex\"] == \"female\"][\"survived\"].mean(), 3))",
       "Seaborn barplot"),
    _q(14, "Seaborn Exercise 2: Pointplot by class and who",
       "The titanic table is loaded as `data`. Plot a pointplot using `class` as the x axis and `survived` for the y axis, with `who` as the `hue` (colour groups). "
       "Then print the survival rate (mean of `survived`) of first-class women (rows with `class == \"First\"` **and** `who == \"woman\"`), rounded to 3 decimals.",
       "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_titanic.csv\")\n\n# Answer here\n",
       "number", "0.978", "Plot + prints 0.978",
       ["Call `sns.pointplot(...)` with `x`, `y`, `hue` and `data` arguments.",
        "Combine two conditions in parentheses with `&` to filter the rows, then take the mean of `\"survived\"` and round it."],
       "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_titanic.csv\")\nsns.pointplot(x=\"class\", y=\"survived\", hue=\"who\", data=data)\nsub = data[(data[\"class\"] == \"First\") & (data[\"who\"] == \"woman\")]\nprint(round(sub[\"survived\"].mean(), 3))",
       "Seaborn pointplot"),
]

MODULE = {
    "id": "m7",
    "title": "Module 7: NumPy & Data Visualization with Seaborn",
    "icon": "📊",
    "summary": "Fast numerical arrays with NumPy (creation, shapes, indexing, operations, broadcasting) and statistical plots with Seaborn.",
    "exercises": _MOD,
}

_NP_IMPORT = "import numpy as np\n"

LESSON = {
    "intro": (
        "# 13. NumPy\n\n"
        "In this module we will learn about NumPy. NumPy is a popular Python package for storing arrays of numbers "
        "and performing computations on them. Not only does this often enable you to write more succinct code, it also "
        "makes the code faster, since most NumPy routines are implemented in C for speed.\n\n"
        "Then, in **14. Data Visualization using Seaborn** (later in this module), you will learn to implement different types of plots and use "
        "Seaborn to visualize and analyze data.\n\n"
        "To use NumPy in your program, you need to import it:\n\n"
        "```python\nimport numpy as np\n```\n"
    ),
    "sections": [
        {
            "heading": "13.1 Array creation",
            "content": (
                "NumPy arrays can be created from Python lists. NumPy supports arrays of arbitrary dimension; for "
                "example, a two-dimensional array can store a matrix. Contrary to Python lists, NumPy arrays must have a "
                "type and all elements of the array must have the same type.\n\n"
                "The main types are `int32` (32-bit integers), `int64` (64-bit integers), `float32` (32-bit real values) "
                "and `float64` (64-bit real values; \"real\" means numbers with decimals). Run each example below, change the numbers, and make sure you understand the output."
            ),
            "examples": [
                _ex("Arrays from lists", _NP_IMPORT + "\nmy_array = np.array([1, 2, 3])\nprint(my_array)\n\nmy_2d_array = np.array([[1, 2, 3], [4, 5, 6]])\nprint(my_2d_array)",
                    "A list of lists gives a 2D array."),
                _ex("Indexing rows, columns and elements", _NP_IMPORT + "\nmy_2d_array = np.array([[1, 2, 3], [4, 5, 6]])\nprint(my_2d_array[1, 2])   # one element, two indices\nprint(my_2d_array[1])      # a row\nprint(my_2d_array[:, 2])   # a column"),
                _ex("Shape and dtype", _NP_IMPORT + "\nmy_array = np.array([1, 2, 3])\nmy_2d_array = np.array([[1, 2, 3], [4, 5, 6]])\nprint(my_array.shape)\nprint(my_2d_array.shape)\nprint(my_array.dtype)\n\nmy_array = np.array([1, 2, 3], dtype=np.float64)\nprint(my_array.dtype)",
                    "The `dtype` can be specified when creating the array."),
                _ex("zeros, arange, linspace, reshape", _NP_IMPORT + "\nprint(np.zeros((2, 3)))   # use np.ones for all ones\nprint(np.arange(5))\nprint(np.arange(3, 5))\nprint(np.linspace(0, 1, 10))   # 10 evenly spaced values in [0, 1]\n\nmy_array = np.array([1, 2, 3, 4, 5, 6])\nprint(my_array.reshape(3, 2))"),
            ],
        },
        {
            "heading": "13.2 Getting Into Shape: Array Shapes and Axes",
            "content": (
                "There are a few concepts that are important to keep in mind, especially as you work with arrays in higher "
                "dimensions.\n\n"
                "Vectors, which are one-dimensional arrays of numbers, are the least complicated to keep track of. Two "
                "dimensions are not too bad either, because they are similar to spreadsheets. But things start to get tricky "
                "at three dimensions, and visualizing four? Forget about it.\n\n"
                "### 13.2.1 Mastering Shape\n\n"
                "Shape is a key concept when you are using multidimensional arrays. At a certain point, it is easier to forget "
                "about visualizing the shape of your data and to instead follow some mental rules and trust NumPy to tell you "
                "the correct shape.\n\n"
                "All arrays have a property called `.shape` that returns a tuple of the size in each dimension. It is less "
                "important which dimension is which, but it is critical that the arrays you pass to functions are in the shape "
                "that the functions expect. A common way to confirm that your data has the proper shape is to print the data "
                "and its shape until you are sure everything is working like you expect.\n\n"
                "In the first example you create an array with a complex shape, check it, and reorder it. The `.reshape()` "
                "method forms a 4 x 3 block of data; when you check the shape, it is exactly what you told it to be. However, "
                "printed arrays quickly become hard to visualize in three or more dimensions. You can also swap the axes "
                "around (i.e. transpose, which swaps rows and columns) with `np.swapaxes`.\n\n"
                "### 13.2.2 Understanding Axes\n\n"
                "The example shows how important it is to know not only what shape your data is in but also which data is in "
                "which axis. In NumPy arrays, axes are zero-indexed and identify which dimension is which. For example, a "
                "two-dimensional array has a vertical axis (axis 0) and a horizontal axis (axis 1). Lots of functions and "
                "commands in NumPy change their behavior based on which axis you tell them to process.\n\n"
                "By default, `.max()` returns the largest value in the entire array, no matter how many dimensions there are. "
                "Once you specify an axis, it performs the calculation for each set of values along that axis. With `axis=0`, "
                "`.max()` selects the maximum of each vertical set of values (each column) and returns a one-dimensional "
                "array. In fact, many of NumPy's functions behave this way: if no axis is specified, they operate on the entire "
                "dataset; otherwise they operate axis-wise.\n\n"
                "NumPy also provides many functions to create arrays (`zeros`, `ones`, `full`, `random.random`)."
            ),
            "examples": [
                _ex("Mastering shape", _NP_IMPORT + "\ntemperatures = np.array([\n    29.3, 42.1, 18.8, 16.1, 38.0, 12.5,\n    12.6, 49.9, 38.6, 31.3, 9.2, 22.2\n]).reshape(4, 3)\nprint(temperatures.shape)\nprint(temperatures)\nprint(np.swapaxes(temperatures, 0, 1))",
                    "`swapaxes(a, 0, 1)` transposes a 2D array."),
                _ex("Understanding axes", _NP_IMPORT + "\ntable = np.array([\n    [5, 3, 7, 1],\n    [2, 6, 7, 9],\n    [1, 1, 1, 1],\n    [4, 3, 2, 0],\n])\nprint(table.max())\nprint(table.max(axis=0))\nprint(table.max(axis=1))"),
                _ex("Functions that create arrays", _NP_IMPORT + "\nprint(np.zeros((2, 2)))     # all zeros\nprint(np.ones((1, 2)))      # all ones\nprint(np.full((2, 2), 7))   # a constant array\nnp.random.seed(1)           # seed so the result is repeatable\nprint(np.random.random((2, 2)))   # random values"),
                _ex("Reshaping a 3D array", _NP_IMPORT + "\na = np.arange(60).reshape(3, 4, 5)\nprint(a.shape)\nprint(a.reshape(5, 4, 3).shape)",
                    "Reshaping keeps all 60 values but changes how they are arranged. Practice: Numpy Exercise 1 asks you to reshape (3, 4, 5) into (5, 4, 3); Exercise 2 asks for row maxima of a random 3x3 array."),
            ],
        },
        {
            "heading": "13.3 Array indexing",
            "content": (
                "NumPy offers several ways to index into arrays.\n\n"
                "**Slicing:** similar to Python lists, NumPy arrays can be sliced. Since arrays may be multidimensional, you "
                "must specify a slice for each dimension of the array. A slice of an array is a *view* into the same data, so "
                "modifying it will modify the original array.\n\n"
                "You can also mix integer indexing with slice indexing. However, doing so yields an array of lower rank than "
                "the original array, while using only slices yields an array of the same rank.\n\n"
                "**Integer array indexing:** when you index into NumPy arrays using slicing, the resulting array view will "
                "always be a subarray of the original array. In contrast, integer array indexing allows you to construct "
                "arbitrary arrays using the data from another array. One useful trick is selecting or mutating one element "
                "from each row of a matrix.\n\n"
                "**Boolean array indexing:** lets you pick out arbitrary elements of an array. Frequently this type of "
                "indexing is used to select the elements of an array that satisfy some condition. If you have more than one "
                "condition, use `&` for AND or `|` for OR; each condition must be flanked by parentheses.\n\n"
                "For brevity we have left out a lot of details about NumPy array indexing; read the documentation to learn more."
            ),
            "examples": [
                _ex("Slicing and views", _NP_IMPORT + "\n# rank 2 array with shape (3, 4)\na = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])\n\n# first 2 rows and columns 1 and 2\nb = a[:2, 1:3]\nprint(b)\n\nprint(a[0, 1])\nb[0, 0] = 77    # b[0, 0] is the same piece of data as a[0, 1]\nprint(a[0, 1])"),
                _ex("Integer indexing mixed with slices", _NP_IMPORT + "\na = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])\nrow_r1 = a[1, :]    # rank 1 view of the second row\nrow_r2 = a[1:2, :]  # rank 2 view of the second row\nrow_r3 = a[[1], :]  # rank 2 view of the second row\nprint(row_r1, row_r1.shape)\nprint(row_r2, row_r2.shape)\nprint(row_r3, row_r3.shape)\n\ncol_r1 = a[:, 1]\ncol_r2 = a[:, 1:2]\nprint(col_r1, col_r1.shape)\nprint(col_r2, col_r2.shape)"),
                _ex("Integer array indexing", _NP_IMPORT + "\na = np.array([[1, 2], [3, 4], [5, 6]])\n\n# The returned array will have shape (3,)\nprint(a[[0, 1, 2], [0, 1, 0]])\n# equivalent to:\nprint(np.array([a[0, 0], a[1, 1], a[2, 0]]))\n\n# the same element can be reused\nprint(a[[0, 0], [1, 1]])\nprint(np.array([a[0, 1], a[0, 1]]))"),
                _ex("One element from each row", _NP_IMPORT + "\na = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])\nprint(a)\n\nb = np.array([0, 2, 0, 1])\n# select one element from each row of a using the indices in b\nprint(a[np.arange(4), b])   # [ 1  6  7 11]\n\n# mutate one element from each row\na[np.arange(4), b] += 10\nprint(a)"),
                _ex("Boolean array indexing", _NP_IMPORT + "\na = np.array([[1, 2], [3, 4], [5, 6]])\n\nbool_idx = (a > 2)   # True where the element is bigger than 2\nprint(bool_idx)\n\nprint(a[bool_idx])   # rank 1 array of the True positions\nprint(a[a > 2])      # all in a single statement"),
            ],
        },
        {
            "heading": "13.4 Basic operations",
            "content": (
                "In NumPy, we express computations directly over arrays. This makes the code much more succinct.\n\n"
                "Arithmetic operations can be performed directly over arrays. For instance, assuming two arrays have a "
                "compatible shape, we can add them. Compare this with the equivalent computation using a `for` loop: not "
                "only is the loop more verbose, it will also run much more slowly.\n\n"
                "In NumPy, functions that operate on arrays in an element-wise fashion are called "
                "[universal functions](https://numpy.org/doc/stable/reference/ufuncs.html), for instance `np.sin`. The vector "
                "inner product is `np.dot`. When the two arguments to `np.dot` are both 2D arrays, `np.dot` becomes matrix "
                "multiplication. Matrix transpose is done with `.transpose()` or `.T` for short."
            ),
            "examples": [
                _ex("Element-wise addition vs a loop", _NP_IMPORT + "\narray_a = np.array([1, 2, 3])\narray_b = np.array([4, 5, 6])\nprint(array_a + array_b)\n\n# the equivalent loop\narray_out = np.zeros_like(array_a)\nfor i in range(len(array_a)):\n    array_out[i] = array_a[i] + array_b[i]\nprint(array_out)"),
                _ex("Universal functions and dot product", _NP_IMPORT + "\narray_a = np.array([1, 2, 3])\narray_b = np.array([4, 5, 6])\nprint(np.sin(array_a))\nprint(np.dot(array_a, array_b))   # 1*4 + 2*5 + 3*6"),
                _ex("Matrix multiplication and transpose", _NP_IMPORT + "\nnp.random.seed(0)\narray_A = np.random.rand(5, 3)\narray_B = np.random.randn(3, 4)\nprint(np.dot(array_A, array_B).shape)   # (5, 4)\nprint(array_A.T.shape)                  # (3, 5)",
                    "Practice: Numpy Exercises 8 and 9 compare the element-wise product with the matrix product."),
            ],
        },
        {
            "heading": "13.5 Numpy Data types",
            "content": (
                "Every NumPy array is a grid of elements of the same type. NumPy provides a large set of numeric datatypes that "
                "you can use to construct arrays. NumPy tries to guess a datatype when you create an array, but functions that "
                "construct arrays usually also include an optional argument to explicitly specify the datatype. You can read "
                "all about NumPy datatypes in the [documentation](http://docs.scipy.org/doc/numpy/reference/arrays.dtypes.html)."
            ),
            "examples": [
                _ex("Choosing a dtype", _NP_IMPORT + "\nx = np.array([1, 2])                 # let numpy choose the datatype\ny = np.array([1.0, 2.0])             # let numpy choose the datatype\nz = np.array([1, 2], dtype=np.int64) # force a particular datatype\nprint(x.dtype, y.dtype, z.dtype)"),
            ],
        },
        {
            "heading": "13.6 Broadcasting",
            "content": (
                "Broadcasting is a powerful mechanism that allows NumPy to work with arrays of different shapes when performing "
                "arithmetic operations. Frequently we have a smaller array and a larger array, and we want to use the smaller "
                "array multiple times to perform some operation on the larger array.\n\n"
                "For example, suppose that we want to add a constant vector to each row of a matrix. We could use an explicit "
                "loop, but when the matrix `x` is very large this could be slow. Adding the vector `v` to each row is equivalent "
                "to stacking multiple copies of `v` vertically into a matrix `vv` and then performing element-wise summation. "
                "NumPy broadcasting lets us do this without actually creating multiple copies of `v`.\n\n"
                "The line `y = x + v` works even though `x` has shape `(4, 3)` and `v` has shape `(3,)`; it works as if `v` "
                "actually had shape `(4, 3)`, where each row was a copy of `v`.\n\n"
                "Broadcasting two arrays together follows these rules:\n\n"
                "1. If the arrays do not have the same rank, prepend the shape of the lower rank array with 1s until both shapes have the same length.\n"
                "2. The two arrays are said to be compatible in a dimension if they have the same size in the dimension, or if one of the arrays has size 1 in that dimension.\n"
                "3. The arrays can be broadcast together if they are compatible in all dimensions.\n"
                "4. After broadcasting, each array behaves as if it had shape equal to the element-wise maximum of shapes of the two input arrays.\n"
                "5. In any dimension where one array had size 1 and the other array had size greater than 1, the first array behaves as if it were copied along that dimension.\n\n"
                "If this explanation does not make sense, read the "
                "[documentation](http://docs.scipy.org/doc/numpy/user/basics.broadcasting.html). "
                "Functions that support broadcasting are known as universal functions; see the "
                "[list](http://docs.scipy.org/doc/numpy/reference/ufuncs.html#available-ufuncs). "
                "Broadcasting typically makes your code more concise and faster, so you should strive to use it where possible."
            ),
            "examples": [
                _ex("Adding a vector to each row: loop", _NP_IMPORT + "\nx = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])\nv = np.array([1, 0, 1])\ny = np.empty_like(x)   # empty matrix with the same shape as x\n\nfor i in range(4):\n    y[i, :] = x[i, :] + v\n\nprint(y)"),
                _ex("Adding a vector to each row: tile", _NP_IMPORT + "\nx = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])\nv = np.array([1, 0, 1])\nvv = np.tile(v, (4, 1))   # stack 4 copies of v on top of each other\nprint(vv)\ny = x + vv                # add x and vv element-wise\nprint(y)"),
                _ex("Adding a vector to each row: broadcasting", _NP_IMPORT + "\nx = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])\nv = np.array([1, 0, 1])\ny = x + v   # broadcasting\nprint(y)"),
                _ex("Outer product", _NP_IMPORT + "\nv = np.array([1, 2, 3])   # shape (3,)\nw = np.array([4, 5])      # shape (2,)\n# reshape v to a column (3, 1), then broadcast against w -> (3, 2)\nprint(np.reshape(v, (3, 1)) * w)"),
                _ex("Vector to rows and to columns of a matrix", _NP_IMPORT + "\nx = np.array([[1, 2, 3], [4, 5, 6]])\nv = np.array([1, 0, 1])\nw = np.array([4, 5])\n\nprint(x + v)            # add v to each row\nprint((x.T + w).T)      # add w to each column (via transpose)\nprint(x + np.reshape(w, (2, 1)))   # same result, by reshaping w\nprint(x * 2)            # multiply by a constant (a scalar has shape ())"),
            ],
        },
        {
            "heading": "13.7 Exercises",
            "content": (
                "This brief overview has touched on many of the important things that you need to know about NumPy, but is far "
                "from complete. Check out the [NumPy reference](http://docs.scipy.org/doc/numpy/reference/) to find out much more.\n\n"
                "The practice exercises for this module include all the **Numpy Exercises 1-10** from the sections above, plus "
                "two final tasks:\n\n"
                "1. Create a 3D array of shape (2, 2, 2), containing 8 values. Access an individual element and a slice.\n"
                "2. Compute the mean value of each feature in the iris dataset. Hint: use the `axis` argument of `np.mean`. "
                "The result should be an array of size 4."
            ),
            "examples": [
                _ex("A 3D array", _NP_IMPORT + "\narr = np.arange(8).reshape(2, 2, 2)\nprint(arr)\nprint(arr[1, 0, 1])\nprint(arr[0])"),
                _ex("Feature means with axis", _NP_IMPORT + "\nX = np.array([[1.0, 2.0], [3.0, 6.0], [5.0, 4.0]])\nprint(np.mean(X, axis=0))   # one mean per column"),
            ],
        },
        {
            "heading": "13.8 Bonus Section: Numpy array vs Python List",
            "content": (
                "NumPy arrays consume less memory than Python lists. In this example a Python `range` and a NumPy array of size "
                "1000 are created, and the size of each element and of the whole container are compared.\n\n"
                "NumPy arrays also take less time when performing operations: multiplying two containers of 1,000,000 elements "
                "is much faster with arrays. (Your timings will differ from machine to machine.)\n\n"
                "Finally, broadcasting operations are possible on NumPy arrays but not on Python lists.\n\n"
                "**Conclusion** - advantages of NumPy arrays over Python lists:\n\n"
                "* They consume less memory.\n"
                "* They are fast compared to Python lists.\n"
                "* They are convenient to use.\n"
            ),
            "examples": [
                _ex("Memory", _NP_IMPORT + "import sys\n\nS = range(1000)\nprint(\"Size of each element of list in bytes: \", sys.getsizeof(S))\nprint(\"Size of the whole list in bytes: \", sys.getsizeof(S) * len(S))\n\nD = np.arange(1000)\nprint(\"Size of each element of the Numpy array in bytes: \", D.itemsize)\nprint(\"Size of the whole Numpy array in bytes: \", D.size * D.itemsize)"),
                _ex("Speed", _NP_IMPORT + "import time\n\nsize = 1000000\nlist1 = range(size)\nlist2 = range(size)\narray1 = np.arange(size)\narray2 = np.arange(size)\n\nt0 = time.time()\nresultant_list = [(a * b) for a, b in zip(list1, list2)]\nlist_time = time.time() - t0\nprint(\"Time taken by lists:\", round(list_time, 3), \"seconds\")\n\nt0 = time.time()\nresultant_array = array1 * array2\narray_time = time.time() - t0\nprint(\"Time taken by NumPy arrays:\", round(array_time, 3), \"seconds\")\nprint(\"NumPy faster:\", array_time < list_time)"),
                _ex("Broadcasting: arrays yes, lists no", _NP_IMPORT + "\nls = [1, 2, 3]\narr = np.array(ls)\n\ntry:\n    ls = ls + 4\nexcept TypeError:\n    print(\"Lists don't support list + int\")\n\narr = arr + 4\nprint(\"Modified Numpy array: \", arr)"),
            ],
        },
        {
            "heading": "13.9 Going further",
            "content": (
                "* NumPy [reference](https://numpy.org/doc/stable/reference/)\n"
                "* SciPy [lectures](https://scipy-lectures.org/)\n"
                "* One-hour [tutorial](https://www.youtube.com/watch?v=QUT1VHiLmmI) on YouTube\n"
            ),
            "examples": [],
        },
        {
            "heading": "14. Data Visualization using Seaborn",
            "content": (
                "Seaborn is a library for making statistical graphics in Python. It builds on top of matplotlib and integrates "
                "closely with pandas data structures.\n\n"
                "The objective of this session is to:\n\n"
                "* know how to implement the different types of plots.\n"
                "* use Seaborn to visualize and analyze data.\n"
            ),
            "examples": [],
        },
        {
            "heading": "14.1 Installing Seaborn",
            "content": (
                "In Google Colab, Seaborn is normally pre-installed. On your own computer you install it with pip, "
                "typed in a terminal (or with a leading `!` in a notebook cell):\n\n"
                "```\npip install seaborn\n```\n\n"
                "Here Seaborn is already installed, so you can just import it."
            ),
            "examples": [
                _ex("Importing Seaborn", "import seaborn as sns\nprint(\"seaborn version:\", sns.__version__)"),
            ],
        },
        {
            "heading": "14.2 Basic plots",
            "content": (
                "There are several built-in datasets that can be used to learn Seaborn. In Colab you list them with "
                "`sns.get_dataset_names()` and load one with `sns.load_dataset(\"iris\")`; that needs internet access, so here the "
                "datasets are supplied as CSV files (`m7_iris.csv` and `m7_titanic.csv`) and loaded with pandas.\n\n"
                "Let us see a simple line plot using the iris dataset. The iris dataset contains five columns: sepal length, "
                "sepal width, petal length, petal width and species. Iris is a flowering plant; researchers measured various "
                "features of different iris flowers and recorded them digitally.\n\n"
                "Further reading: [Introduction to Seaborn](https://www.geeksforgeeks.org/introduction-to-seaborn-python/), "
                "[Plotting graph using Seaborn](https://www.geeksforgeeks.org/plotting-graph-using-seaborn-python/)."
            ),
            "examples": [
                _ex("A first line plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\n# loading dataset (sns.load_dataset(\"iris\") in Colab)\ndata = pd.read_csv(\"m7_iris.csv\")\nprint(data.head())\n\n# draw lineplot\nsns.lineplot(x=\"sepal_length\", y=\"sepal_width\", data=data)",
                    "A simple line plot is created using the `lineplot()` method."),
            ],
        },
        {
            "heading": "14.3 Generating different types of Graphs using Seaborn",
            "content": (
                "### Scatter plot\n\n"
                "The iris dataset contains the flower's petal size (length and width) and sepal size (length and width). These "
                "features are used to classify the type of iris (Setosa, Versicolour and Virginica). A scatterplot requires data "
                "for its x-axis and y-axis. We can also pass `hue` to color the dots by a categorical column.\n\n"
                "In the plot we can observe that an iris flower with a sepal length < 6 cm and petal length < 2 cm is most "
                "likely of type setosa. Although there is no distinct boundary between versicolor and virginica, a flower with "
                "petal length between 2 cm and 5 cm is most likely versicolor, while petal length > 5 cm is most likely virginica.\n\n"
                "### Joint plot\n\n"
                "A joint plot is also used to plot the correlation between data. `kind` is the kind of plot: `'scatter'`, "
                "`'hist'`, `'hex'`, `'kde'`, `'reg'` or `'resid'`.\n\n"
                "### Heatmaps\n\n"
                "A heat map can be used to visualize confusion matrices and correlation. We can customize the colour scheme, "
                "the minimum/maximum values and annotations. Based on the heatmap we can conclude that sepal length has a high "
                "positive correlation with petal length and petal width, while sepal width has a negative correlation with "
                "petal length and petal width.\n\n"
                "### Count plot\n\n"
                "A count plot is helpful when dealing with categorical values. It plots the frequency of the different "
                "categories (`data` is the dataframe, `x` the column name).\n\n"
                "### KDE Plot\n\n"
                "A Kernel Density Estimate (KDE) plot is used to plot the distribution of continuous data (`color` sets the "
                "colour of the graph).\n\n"
                "### Distribution plot\n\n"
                "A distribution plot is similar to a KDE plot and is also used for continuous data. `kde` is `False` by default; "
                "set it to `True` to draw a KDE curve over the bars. `bins` is the number of bars: the lower the number, the "
                "wider the bars and intervals."
            ),
            "examples": [
                _ex("Scatter plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\nsns.scatterplot(x=\"sepal_length\", y=\"petal_length\", data=data, hue=\"species\")"),
                _ex("Joint plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\nsns.jointplot(x=\"sepal_length\", y=\"petal_length\", data=data, kind=\"reg\")"),
                _ex("Heatmap", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\ncorr = data.corr(numeric_only=True)   # correlation of the numeric columns\nprint(corr.round(2))\nsns.heatmap(corr)"),
                _ex("Customised heatmap", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\ncorr = data.corr(numeric_only=True)\nsns.heatmap(corr, cmap=[\"red\", \"green\", \"blue\"], vmin=-0.5, vmax=0.6, annot=True)"),
                _ex("Count plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\nsns.countplot(x=\"petal_length\", data=data)\n\nplt.figure()\nsns.countplot(x=\"petal_length\", hue=\"species\", data=data, palette=\"Set1\")"),
                _ex("KDE plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\nsns.kdeplot(x=\"petal_length\", data=data, color=\"black\")"),
                _ex("Distribution plot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_iris.csv\")\nsns.displot(x=\"petal_length\", kde=True, bins=5, data=data)"),
            ],
        },
        {
            "heading": "14.4 Exercises",
            "content": (
                "We will be working with the famous *titanic* dataset for these exercises (`m7_titanic.csv`, the same table "
                "as `sns.load_dataset(\"titanic\")`).\n\n"
                "1. Plot a barplot graph showing the titanic survivors according to gender.\n"
                "2. Plot a pointplot graph using `class` as the x axis and `survived` for the y axis. Use `who` as the hue."
            ),
            "examples": [
                _ex("Look at the titanic data", "import pandas as pd\n\ndata = pd.read_csv(\"m7_titanic.csv\")\nprint(data.shape)\nprint(data[[\"survived\", \"sex\", \"class\", \"who\"]].head())"),
                _ex("Worked answer: barplot", "import pandas as pd\nimport seaborn as sns\nimport matplotlib.pyplot as plt\n\ndata = pd.read_csv(\"m7_titanic.csv\")\nsns.barplot(x=\"sex\", y=\"survived\", data=data)"),
            ],
        },
        {
            "heading": "Further Reading",
            "content": (
                "* [NumPy documentation](https://numpy.org/doc/stable/) and the [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)\n"
                "* [NumPy broadcasting guide](https://numpy.org/doc/stable/user/basics.broadcasting.html)\n"
                "* [Seaborn tutorial](https://seaborn.pydata.org/tutorial.html) and [example gallery](https://seaborn.pydata.org/examples/index.html)\n"
                "* [Matplotlib documentation](https://matplotlib.org/stable/)\n"
                "* Harris CR *et al.* (2020) Array programming with NumPy. *Nature* 585:357-362. "
                "[doi:10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2)\n"
                "* Waskom M (2021) seaborn: statistical data visualization. *JOSS* 6(60):3021. "
                "[doi:10.21105/joss.03021](https://doi.org/10.21105/joss.03021)\n"
            ),
            "examples": [],
        },
    ],
}
