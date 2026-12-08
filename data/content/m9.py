MODULE = {'id': 'm9',
 'title': 'Module 9: Multidimensional Data with Xarray',
 'icon': '🧊',
 'summary': 'Handle labelled N-dimensional data with xarray: DataArray, Dataset, selection, masking, merging and '
            'aggregation, using VCF-like genotype data.',
 'exercises': [{'id': 'm9_e1',
                'title': 'Shape of a DataArray',
                'question': 'Create the 4 x 3 DataArray `foo` shown below (setup provided). Print its `shape`.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# print the shape of foo\n',
                'check_type': 'exact',
                'expected_output': '(4, 3)',
                'expected_description': 'The tuple (4, 3)',
                'hints': ['`foo.shape` gives a tuple of the length of each dimension.', 'Wrap it in `print()`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'print(foo.shape)',
                'topic': 'Creating a DataArray'},
               {'id': 'm9_e2',
                'title': 'Dimension names',
                'question': 'Print the dimension names of `foo` as a Python list.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# print list of dimension names\n',
                'check_type': 'exact',
                'expected_output': "['time', 'space']",
                'expected_description': "['time', 'space']",
                'hints': ['`foo.dims` is a tuple of names.', 'Use `list(...)` to convert it.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'print(list(foo.dims))',
                'topic': 'DataArray properties'},
               {'id': 'm9_e3',
                'title': 'Modify values in place',
                'question': 'Double the values of `foo` in place by assigning to `foo.values`, then print the sum of '
                            'all values.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# double foo.values in place, then print the sum\n',
                'check_type': 'number',
                'expected_output': '132',
                'expected_description': '132',
                'hints': ['`foo.values = 2 * foo.values` changes the data.', 'Use `foo.values.sum()` and print it.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'foo.values = 2 * foo.values\n'
                            'print(foo.values.sum())',
                'topic': 'DataArray properties'},
               {'id': 'm9_e4',
                'title': 'Name and attributes',
                'question': 'Set the name of `foo` to `"temperature"` and add an attribute `units` with value '
                            '`"celsius"`. Print the name and then the units on separate lines.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# set name and attrs, then print them\n',
                'check_type': 'exact',
                'expected_output': 'temperature\ncelsius',
                'expected_description': 'temperature then celsius on two lines',
                'hints': ['`foo.name = ...` sets the name.', '`foo.attrs` is a dict: `foo.attrs["units"] = ...`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'foo.name = "temperature"\n'
                            'foo.attrs["units"] = "celsius"\n'
                            'print(foo.name)\n'
                            'print(foo.attrs["units"])',
                'topic': 'DataArray properties'},
               {'id': 'm9_e5',
                'title': 'Rename a DataArray',
                'question': 'Use `rename()` to create `bar` from `foo` with name `"bar"`. Print `bar.name` and then '
                            '`foo.name` (which should still be `None`).\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# create bar with rename and print both names\n',
                'check_type': 'exact',
                'expected_output': 'bar\nNone',
                'expected_description': 'bar then None',
                'hints': ['`foo.rename("bar")` returns a new DataArray.', 'Print `bar.name`, then `foo.name`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'bar = foo.rename("bar")\n'
                            'print(bar.name)\n'
                            'print(foo.name)',
                'topic': 'DataArray properties'},
               {'id': 'm9_e6',
                'title': 'Add a coordinate',
                'question': 'Add a coordinate `ranking` along the `space` dimension with values 1, 2, 3, then print '
                            'its values as a list. Then delete it and print the list of coordinate names.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# add the coordinate, print values, delete it, print coord names\n',
                'check_type': 'exact',
                'expected_output': "[1, 2, 3]\n['time', 'space']",
                'expected_description': "[1, 2, 3] then ['time', 'space']",
                'hints': ['Use `foo["ranking"] = ("space", [1, 2, 3])`.',
                          '`del foo["ranking"]` removes it.',
                          '`list(foo.coords)` lists coordinate names.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'foo["ranking"] = ("space", [1, 2, 3])\n'
                            'print(foo.coords["ranking"].values.tolist())\n'
                            'del foo["ranking"]\n'
                            'print(list(foo.coords))',
                'topic': 'DataArray Coordinates'},
               {'id': 'm9_e7',
                'title': 'Positional and label selection',
                'question': 'Print, on separate lines, the value at time index 2 / space `"IN"` using `isel` and then '
                            'using `sel` (with `foo.time[2]` or the date `"2000-01-03"`). Use `.item()`.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'data = np.arange(12).reshape(4, 3)\n'
                                'locs = ["IA", "IL", "IN"]\n'
                                'times = pd.date_range("2000-01-01", periods=4)\n'
                                'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                '\n'
                                '# isel then sel, print .item()\n',
                'check_type': 'exact',
                'expected_output': '8\n8',
                'expected_description': '8 on two lines',
                'hints': ['`isel` uses integer positions: `foo.isel(time=2, space=2)`.',
                          '`sel` uses labels: `foo.sel(time="2000-01-03", space="IN")`.',
                          '`.item()` converts a single value to a Python number.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'data = np.arange(12).reshape(4, 3)\n'
                            'locs = ["IA", "IL", "IN"]\n'
                            'times = pd.date_range("2000-01-01", periods=4)\n'
                            'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                            '\n'
                            'print(foo.isel(time=2, space=2).item())\n'
                            'print(foo.sel(time="2000-01-03", space="IN").item())',
                'topic': 'Indexing and selecting data'},
               {'id': 'm9_e8',
                'title': 'Dataset contents',
                'question': 'The genotype Dataset `ds` is created for you (6 samples, 10 variants, ploidy 2, plus '
                            '`height`). Print the list of data variable names, then the shape of `ds["genotype"]`.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# print variable names, then genotype shape\n',
                'check_type': 'exact',
                'expected_output': "['sample_id', 'variant_id', 'genotype', 'height']\n(6, 10, 2)",
                'expected_description': 'variable list then (6, 10, 2)',
                'hints': ['`list(ds.data_vars)` gives the variable names.',
                          '`ds["genotype"].shape` is the shape of that DataArray.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'print(list(ds.data_vars))\n'
                            'print(ds["genotype"].shape)',
                'topic': 'Creating a Dataset'},
               {'id': 'm9_e9',
                'title': 'Drop variables and dimensions',
                'question': 'Print the list of variable names that remain after `ds.drop_vars("variant_id")`, and then '
                            'after `ds.drop_dims("samples")`, on separate lines.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# two prints\n',
                'check_type': 'exact',
                'expected_output': "['sample_id', 'genotype', 'height']\n['variant_id']",
                'expected_description': 'two lists',
                'hints': ['`drop_vars` removes the named variable only.',
                          "`drop_dims('samples')` removes every variable that uses the `samples` dimension, leaving "
                          'only `variant_id`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'print(list(ds.drop_vars("variant_id").data_vars))\n'
                            'print(list(ds.drop_dims("samples").data_vars))',
                'topic': 'Transforming datasets'},
               {'id': 'm9_e10',
                'title': 'Rename variables',
                'question': 'Rename `sample_id` to `sample_code` in `ds` (using `rename`) and print the list of data '
                            'variables of the result.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# rename and print list(...data_vars)\n',
                'check_type': 'exact',
                'expected_output': "['sample_code', 'variant_id', 'genotype', 'height']",
                'expected_description': "the variable list with 'sample_code' in place of 'sample_id'",
                'hints': ['Pass a dictionary `{old: new}` to `rename`.', 'Print `list(r.data_vars)`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'r = ds.rename({"sample_id": "sample_code"})\n'
                            'print(list(r.data_vars))',
                'topic': 'Renaming variables'},
               {'id': 'm9_e11',
                'title': 'Select samples with sel',
                'question': 'Use `ds.sel(...)` with a Boolean condition to select samples HG2 or HG6 and print their '
                            '`sample_id` values as a list.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# select HG2 or HG6\n',
                'check_type': 'exact',
                'expected_output': "['HG2', 'HG6']",
                'expected_description': "['HG2', 'HG6']",
                'hints': ['Build the condition with `|` (OR) and parentheses around each comparison.',
                          'Use `ds.sel(samples=condition)`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'sub = ds.sel(samples=((ds.sample_id == "HG2") | (ds.sample_id == "HG6")))\n'
                            'print(sub.sample_id.values.tolist())',
                'topic': 'Indexing with dimension names'},
               {'id': 'm9_e12',
                'title': 'Concatenate a new variant',
                'question': '`new_gen` holds the genotype of a new variant for the 6 samples (dims `samples`, '
                            '`homolog`). Concatenate it to `ds.genotype` along `variants` and print the new shape.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], '
                                'dims=("samples", "homolog"))\n'
                                '\n'
                                '# concat and print shape\n',
                'check_type': 'exact',
                'expected_output': '(6, 11, 2)',
                'expected_description': '(6, 11, 2)',
                'hints': ['Use `xr.concat([ds.genotype, new_gen], dim="variants")`.', 'Print `.shape` of the result.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], dims=("samples", '
                            '"homolog"))\n'
                            '\n'
                            'out = xr.concat([ds.genotype, new_gen], dim="variants")\n'
                            'print(out.shape)',
                'topic': 'Concatenate'},
               {'id': 'm9_e13',
                'title': 'Merge datasets',
                'question': '`h` is a Dataset with variable `weight` indexed by `samples` (HG1..HG6 labels). Merge '
                            "`ds2` (the genotype data without height, `ds.drop_vars('height')` with labelled samples) "
                            'and `h` using `xr.merge`, and print the list of data variables.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                "ds2 = ds.drop_vars('height').assign_coords(samples=sample_id)\n"
                                'h = xr.Dataset({"weight": (["samples"], [60, 55, 80, 72, 90, 65])}, '
                                'coords={"samples": sample_id})\n'
                                '\n'
                                '# merge and print list(...data_vars)\n',
                'check_type': 'exact',
                'expected_output': "['sample_id', 'variant_id', 'genotype', 'weight']",
                'expected_description': "['sample_id', 'variant_id', 'genotype', 'weight']",
                'hints': ['`xr.merge([a, b])` takes a list of Datasets.', 'Print `list(m.data_vars)`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            "ds2 = ds.drop_vars('height').assign_coords(samples=sample_id)\n"
                            'h = xr.Dataset({"weight": (["samples"], [60, 55, 80, 72, 90, 65])}, coords={"samples": '
                            'sample_id})\n'
                            '\n'
                            'm = xr.merge([ds2, h])\n'
                            'print(list(m.data_vars))',
                'topic': 'Merge'},
               {'id': 'm9_e14',
                'title': 'Mask with where',
                'question': 'Use `ds.where(ds.height > 170)` and print how many samples are masked (NaN) in `height` '
                            '(use `np.isnan(...).sum()` and `int`).\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# count NaN heights after masking\n',
                'check_type': 'number',
                'expected_output': '3',
                'expected_description': '3',
                'hints': ['`where` replaces values not meeting the condition with NaN.',
                          '`np.isnan(m.height.values).sum()` counts them.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'm = ds.where(ds.height > 170)\n'
                            'print(int(np.isnan(m.height.values).sum()))',
                'topic': 'Masking with where'},
               {'id': 'm9_e15',
                'title': 'Mask-based filtering',
                'question': 'Create a mask for samples taller than 170, select them with `sel`, and print their '
                            '`sample_id` values as a list.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# mask, sel, print sample ids\n',
                'check_type': 'exact',
                'expected_output': "['HG1', 'HG3', 'HG5']",
                'expected_description': "['HG1', 'HG3', 'HG5']",
                'hints': ['`mask = ds.height > 170`.', '`ds.sel(samples=mask)`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'mask = ds.height > 170\n'
                            'print(ds.sel(samples=mask).sample_id.values.tolist())',
                'topic': 'Masked-based indexing and filtering'},
               {'id': 'm9_e16',
                'title': 'isin',
                'question': 'Use `isin` to test which variants in `ds.variant_id` are in `["rs1", "rs3", '
                            '"rs10"]`. Print the result as a Python list of booleans (one per variant).\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# use isin and .values.tolist()\n',
                'check_type': 'exact',
                'expected_output': '[True, False, True, False, False, False, False, False, False, True]',
                'expected_description': 'booleans list',
                'hints': ['`ds.variant_id.isin([...])` returns a boolean DataArray.',
                          'Convert with `.values.tolist()`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'print(ds.variant_id.isin(["rs1", "rs3", "rs10"]).values.tolist())',
                'topic': 'Selecting values with isin'},
               {'id': 'm9_e17',
                'title': 'all and any',
                'question': 'Check whether *all* samples have height over 170 and whether *any* sample has height over '
                            '175. Print each result with `.item()` on separate lines.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# print all and any results\n',
                'check_type': 'exact',
                'expected_output': 'False\nTrue',
                'expected_description': 'False then True',
                'hints': ['`.all(dim="samples")` is True only if every sample satisfies the condition.',
                          '`.any(dim="samples")` is True if at least one does.',
                          'Use `.item()` to print a plain True/False.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'print((ds.height > 170).all(dim="samples").item())\n'
                            'print((ds.height > 175).any(dim="samples").item())',
                'topic': 'Applying logical operators in DataArrays using .any() and .all() functions'},
               {'id': 'm9_e18',
                'title': 'Assign values with xr.where',
                'question': 'For samples with height > 170 at variant `rs2`, assign genotype `[0, 0]` using '
                            '`xr.where`. Then print `ds["genotype"].sel(samples=ds.height > 170, '
                            'variants=(ds.variant_id == "rs2")).values.tolist()`.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# build mask, assign, print\n',
                'check_type': 'exact',
                'expected_output': '[[[0, 0]], [[0, 0]], [[0, 0]]]',
                'expected_description': '[[[0, 0]], [[0, 0]], [[0, 0]]]',
                'hints': ['The mask combines two conditions with `&`.',
                          '`xr.where(condition, x, y)` uses `x` where the condition is True and `y` elsewhere; `x` can be a small DataArray with dimension `homolog`.',
                          'Assign the result back to `ds["genotype"]`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'mask = (ds.height > 170) & (ds.variant_id == "rs2")\n'
                            'ds["genotype"] = xr.where(mask, xr.DataArray([0, 0], dims="homolog"), ds.genotype)\n'
                            'print(ds["genotype"].sel(samples=ds.height > 170, variants=(ds.variant_id == '
                            '"rs2")).values.tolist())',
                'topic': 'Assigning values with indexing'},
               {'id': 'm9_e19',
                'title': 'Add variant rs11',
                'question': '`new_gen` is the genotype of a new variant. Concatenate it to the genotype, add `rs11` to '
                            'the variant IDs, put both into a deep copy `new_ds` (after dropping the `variants` '
                            'dimension), then print the number of variants and the last variant ID on separate lines.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], '
                                'dims=("samples", "homolog"))\n'
                                '\n'
                                '# build new_ds\n',
                'check_type': 'exact',
                'expected_output': '11\nrs11',
                'expected_description': '11 then rs11',
                'hints': ['`xr.concat(..., dim="variants")` for both arrays; for the ID use `xr.DataArray("rs11")`.',
                          '`ds.copy(deep=True).drop_dims("variants")` first, then assign.',
                          'Print `new_ds.sizes["variants"]` and `new_ds.variant_id.values[-1]`.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], dims=("samples", '
                            '"homolog"))\n'
                            '\n'
                            'g = xr.concat([ds["genotype"], new_gen], dim="variants")\n'
                            'v = xr.concat([ds["variant_id"], xr.DataArray("rs11")], dim="variants")\n'
                            'new_ds = ds.copy(deep=True).drop_dims("variants")\n'
                            'new_ds["genotype"] = g\n'
                            'new_ds["variant_id"] = v\n'
                            'print(new_ds.sizes["variants"])\n'
                            'print(new_ds.variant_id.values[-1])',
                'topic': 'Putting the updated variable back into the Dataset'},
               {'id': 'm9_e20',
                'title': 'Aggregation',
                'question': 'Print the sum and the mean of `ds.height` along `samples` (use `.item()`), on separate '
                            'lines.\n'
                            '\n'
                            'The data are created for you in the starter code.',
                'starter_code': 'import numpy as np\n'
                                'import pandas as pd\n'
                                'import xarray as xr\n'
                                '\n'
                                'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                                '"rs10"])\n'
                                '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                'ds = xr.Dataset({\n'
                                '    "sample_id": (["samples"], sample_id),\n'
                                '    "variant_id": (["variants"], variant_id),\n'
                                '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                '    "height": (["samples"], height),\n'
                                '})\n'
                                '\n'
                                '# sum then mean\n',
                'check_type': 'exact',
                'expected_output': '1034\n172.33333333333334',
                'expected_description': 'the sum 1034, then the mean 172.33333333333334, on two lines',
                'hints': ['`ds.height.sum(dim="samples")`.', '`.item()` gives a plain number.'],
                'solution': 'import numpy as np\n'
                            'import pandas as pd\n'
                            'import xarray as xr\n'
                            '\n'
                            'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                            'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", "rs9", '
                            '"rs10"])\n'
                            '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                            'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                            'height = np.array([172, 165, 178, 170, 181, 168])\n'
                            'ds = xr.Dataset({\n'
                            '    "sample_id": (["samples"], sample_id),\n'
                            '    "variant_id": (["variants"], variant_id),\n'
                            '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                            '    "height": (["samples"], height),\n'
                            '})\n'
                            '\n'
                            'print(ds.height.sum(dim="samples").item())\n'
                            'print(ds.height.mean(dim="samples").item())',
                'topic': 'Aggregation'}]}

LESSON = {'intro': 'In the Pandas module we learnt to handle data that are two-dimensional (rows and columns). What if the data '
          'are three or four dimensional? An image is three dimensional: height, width and 3 RGB colour channels. A '
          'video adds a fourth dimension, time.\n'
          '\n'
          'Above two dimensions it becomes impossible to picture the data as a table, so Pandas is no longer a good '
          'fit. **Xarray** tackles this problem: it provides data structures and functions to handle and analyse '
          'multi-dimensional, *labelled* data. In bioinformatics, a typical example is a VCF file (genotypes for many '
          'samples x many variants x 2 chromosome copies).',
 'sections': [{'heading': 'Overview: Why xarray?',
               'content': 'Xarray introduces labels in the form of **dimensions**, **coordinates** and **attributes** '
                          'on top of raw NumPy-like multidimensional arrays. This gives a more intuitive, more concise '
                          'and less error-prone analysis experience.',
               'examples': []},
              {'heading': 'What labels enable',
               'content': 'Multi-dimensional (N-dimensional, ND) arrays are an essential part of computational '
                          'science: physics, astronomy, geoscience, bioinformatics, engineering, finance and deep '
                          'learning. NumPy gives the raw ND array, but real datasets are more than numbers: they have '
                          'labels that say how the values map to samples, locations, time and so on.\n'
                          '\n'
                          "Xarray uses *dimension names* instead of axis numbers (`dim='time'` instead of `axis=0`). "
                          'You do not need to remember the order of the dimensions or insert dummy dimensions of size '
                          '1 to align arrays (`np.newaxis`).\n'
                          '\n'
                          'The immediate payoff is that you write less code. The long-term payoff is that you '
                          'understand what you were thinking when you come back weeks or months later.\n'
                          '\n'
                          'An example of a multi-dimensional xarray Dataset is an imported VCF file. It has several '
                          'dimensions - samples, variants and ploidy - and each dimension can have its own metadata '
                          '(sample ID, sex, cohort for the samples dimension).',
               'examples': []},
              {'heading': 'Core data structures',
               'content': 'Xarray has two core data structures that build on NumPy and pandas. Both are fundamentally '
                          'N-dimensional:\n'
                          '\n'
                          '* **DataArray** is a labelled, N-dimensional array. It is an N-D generalisation of a '
                          '`pandas.Series`.\n'
                          '* **Dataset** is a multi-dimensional, in-memory array database. It is a dict-like container '
                          'of DataArray objects aligned along shared dimensions, and plays the role of the '
                          '`pandas.DataFrame`.',
               'examples': []},
              {'heading': 'Importing modules',
               'content': 'To begin, import numpy, pandas and xarray with their customary abbreviations:',
               'examples': [{'title': 'Import the modules',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     'print(xr.__name__)\n',
                             'note': 'Xarray is normally imported as `xr`.'}]},
              {'heading': 'DataArray',
               'content': "`xarray.DataArray` is xarray's implementation of a labelled, multi-dimensional array. Its "
                          'key properties are:\n'
                          '\n'
                          '* `values`: a `numpy.ndarray` holding the values\n'
                          "* `dims`: the dimension name of each axis (e.g. `('x', 'y', 'z')`)\n"
                          '* `coords`: a dict-like container of arrays (coordinates) that label each point (numbers, '
                          'dates, strings)\n'
                          '* `attrs`: a dict holding arbitrary metadata\n'
                          '\n'
                          'Dimensions give names that xarray uses instead of the `axis` argument of numpy functions. '
                          'Coordinates enable fast label-based indexing and alignment, like the index of a pandas '
                          'Series. A DataArray can also have a `name`.',
               'examples': []},
              {'heading': 'Creating a DataArray',
               'content': 'The DataArray constructor takes:\n'
                          '\n'
                          '* `data`: a multi-dimensional array of values (numpy array, Series, DataFrame...)\n'
                          '* `coords`: a list or dictionary of coordinates. If a list, it is a list of tuples '
                          '`(dimension name, coordinate values)`\n'
                          '* `dims`: a list of dimension names. If omitted and coords is a list of tuples, names are '
                          'taken from coords\n'
                          '* `attrs`: a dictionary of attributes\n'
                          '* `name`: a string naming the array\n'
                          '\n'
                          'Here is a 4 x 3 array of measurements for 4 days at 3 locations (we use fixed numbers '
                          'instead of random ones so the output is always the same):',
               'examples': [{'title': 'Create a labelled DataArray',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     'print(foo)\n',
                             'note': 'This is the equivalent of a table with `time` as the rows and `space` as the '
                                     'columns.'},
                            {'title': 'Only data is required',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'bare = xr.DataArray(data)\n'
                                     'print(bare.dims)\n'
                                     'print(list(bare.coords))\n',
                             'note': 'Dimension names always exist: if you do not give them, defaults of the form '
                                     '`dim_N` are created. Coordinates are optional, and dimensions do not get '
                                     'automatic coordinate labels.'},
                            {'title': 'Coordinates as list of tuples or dict',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'a = xr.DataArray(data, coords=[("time", times), ("space", locs)])\n'
                                     'b = xr.DataArray(data, coords={"time": times, "space": locs})\n'
                                     'print(a.dims, b.dims)\n'
                                     'print(a.equals(b))\n',
                             'note': 'Coordinates can be a list of tuples `[(dim, coord)]` or a dictionary `{dim: '
                                     'coord}`.'}]},
              {'heading': 'DataArray properties',
               'content': "Let's look at the important properties of our array: `values`, `dims`, `size`, `coords`, "
                          '`attrs` and `name`.',
               'examples': [{'title': 'values, dims, size',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'print(foo.values)\n'
                                     'print(foo.dims)\n'
                                     'print(foo.size)  # total number of values in all dimensions\n',
                             'note': ''},
                            {'title': 'coords, attrs, name',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'print(foo.coords)\n'
                                     'print(foo.attrs)  # metadata in the DataArray (empty for now)\n'
                                     'print(foo.name)\n',
                             'note': ''},
                            {'title': 'Modify values in place',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'foo.values = 1.0 * foo.values\n'
                                     'print(foo.values.dtype)\n',
                             'note': 'You can modify values in place by assigning to `.values`.'},
                            {'title': 'Fill in the metadata',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'foo.name = "foo"\n'
                                     'foo.attrs["units"] = "meters"\n'
                                     'print(foo.name, foo.attrs)\n',
                             'note': 'Now fill in some of the missing metadata.'},
                            {'title': 'Rename a DataArray',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'foo.name = "foo"\n'
                                     'bar = foo.rename("bar")\n'
                                     'print(bar.name, foo.name)\n',
                             'note': '`rename()` returns a new object; the original keeps its name.'}]},
              {'heading': 'DataArray Coordinates',
               'content': 'The `coords` property is dict-like. Individual coordinates can be accessed by name, or by '
                          'indexing the data array itself. They are also DataArray objects holding the tick labels of '
                          'each dimension.\n'
                          '\n'
                          'Coordinates can also be set or removed with dictionary-like syntax.',
               'examples': [{'title': 'Access coordinates',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'print(foo.coords["space"].values)\n'
                                     'print(foo["space"].values)\n',
                             'note': ''},
                            {'title': 'Add and delete a coordinate',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'foo["ranking"] = ("space", [1, 2, 3])\n'
                                     'print(list(foo.coords))\n'
                                     'del foo["ranking"]\n'
                                     'print(list(foo.coords))\n',
                             'note': ''}]},
              {'heading': 'Dataset',
               'content': "`xarray.Dataset` is xarray's multi-dimensional equivalent of a DataFrame: a dict-like "
                          'container of labelled arrays (DataArray objects) with aligned dimensions. Datasets have '
                          'four key properties:\n'
                          '\n'
                          "* `dims`: mapping from dimension names to the length of each dimension (e.g. `{'x': 6, 'y': "
                          "6, 'time': 8}`)\n"
                          '* `data_vars`: a dict-like container of DataArrays (the variables)\n'
                          '* `coords`: another dict-like container of DataArrays that label the points of the data '
                          'variables\n'
                          '* `attrs`: a dict of arbitrary metadata\n'
                          '\n'
                          "The distinction between 'data' and 'coordinates' is mostly semantic; dictionary-like access "
                          'on a Dataset gives variables from either category.\n'
                          '\n'
                          "A VCF file could be structured as a Dataset: the sample data 'ID', 'Sex', 'Cohort' and "
                          "'Pedigree info' are DataArray variables along the `samples` dimension, the variant data are "
                          'along `variants`, and the genotype uses `samples`, `variants` and `homolog` (ploidy).',
               'examples': []},
              {'heading': 'Creating a Dataset',
               'content': 'To make a Dataset from scratch, supply dictionaries for variables (`data_vars`), '
                          'coordinates (`coords`) and attributes (`attrs`).\n'
                          '\n'
                          '* `data_vars` is a dictionary where each key is a variable name and each value is a '
                          'DataArray / Variable, a tuple `(dims, data[, attrs])`, a pandas object, or a 1D array/list\n'
                          '* `coords` is a dictionary of the same form\n'
                          '* `attrs` is a dictionary\n'
                          '\n'
                          "Let's create some fake data for the VCF-like example: 6 samples, 10 variants, ploidy 2.",
               'examples': [{'title': 'Create the Dataset',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     'print(ds)\n',
                             'note': ''},
                            {'title': "Why aren't IDs coordinates?",
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print(list(ds.data_vars))\n'
                                     'print(list(ds.coords))\n',
                             'note': 'There is not much difference between putting IDs as coordinates or variables - '
                                     'it is your preference. However, xarray uses the distinction for indexing and '
                                     'computations (this becomes clear when merging). In practice, coordinates are '
                                     'constant/fixed/independent quantities and data variables are '
                                     'varying/measured/dependent quantities.'},
                            {'title': 'From a pandas DataFrame',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'df = pd.DataFrame({"sample_id": sample_id, "height": height})\n'
                                     'h = df.to_xarray()\n'
                                     '# set_index changes the index to sample_id; rename gives the dimension a nicer '
                                     'name\n'
                                     'h = h.set_index({"index": "sample_id"}).rename({"index": "samples"})\n'
                                     'print(h)\n',
                             'note': 'You can convert a pandas DataFrame to a Dataset with `to_xarray()`.'}]},
              {'heading': 'Dataset contents',
               'content': 'Dataset implements the Python mapping interface, with values given by DataArray objects. '
                          'Valid keys include every coordinate and data variable. Data variables and coordinates are '
                          'also held in the `data_vars` and `coords` attributes. Like data arrays, datasets store '
                          'arbitrary metadata in `attrs`.',
               'examples': [{'title': 'Mapping interface',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print("genotype" in ds)\n'
                                     'print(ds["genotype"].shape)\n'
                                     'print(list(ds.data_vars))\n'
                                     'print(list(ds.coords))  # no coordinates in ds -> empty\n',
                             'note': ''},
                            {'title': 'Dataset attributes',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print(ds.attrs)\n'
                                     'ds.attrs["title"] = "example genotype data"\n'
                                     'print(ds.attrs)\n',
                             'note': ''}]},
              {'heading': 'Dictionary like methods',
               'content': "We can update a dataset in place with Python's standard dictionary syntax. You have to "
                          'provide a tuple `([dimension names], numpy array)`; otherwise xarray raises an error '
                          'because it cannot set a multi-dimensional variable without explicit dimension names.',
               'examples': [{'title': 'Replace a variable',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'new_genotype = 1 - genotype\n'
                                     'ds["genotype"] = (["samples", "variants", "homolog"], new_genotype)\n'
                                     'print(int(ds["genotype"].sum()), int(genotype.sum()))\n',
                             'note': ''}]},
              {'heading': 'Transforming datasets',
               'content': 'Besides dictionary-like methods, xarray has methods (like pandas) that transform datasets '
                          'into new objects.\n'
                          '\n'
                          'To remove variables, select an explicit list of names by indexing with a list, or use '
                          '`drop_vars()`. To remove a dimension use `drop_dims()`: any variables using that dimension '
                          'are dropped.',
               'examples': [{'title': 'Select and drop variables',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print(list(ds[["sample_id"]].data_vars))\n'
                                     'print(list(ds[["sample_id", "variant_id"]].data_vars))\n'
                                     'print(list(ds.drop_vars("variant_id").data_vars))\n',
                             'note': ''},
                            {'title': 'Drop a dimension',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print(list(ds.drop_dims("samples").data_vars))\n',
                             'note': 'Everything on the `samples` dimension disappears.'}]},
              {'heading': 'Renaming variables',
               'content': 'Another useful option is the `rename()` method to rename dataset variables:',
               'examples': [{'title': 'Rename variables',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'r = ds.rename({"sample_id": "sample_code", "variant_id": "variant_code"})\n'
                                     'print(list(r.data_vars))\n',
                             'note': ''}]},
              {'heading': 'Indexing and selecting data',
               'content': 'Xarray offers flexible indexing that combines the best of NumPy and pandas. The most basic '
                          "way to access elements of a DataArray is Python's `[]`, e.g. `array[i, j]`. Because xarray "
                          'objects store coordinates, label-based indexing similar to `pandas.DataFrame.loc` is also '
                          'possible. And since dimensions have names, you can refer to them by name instead of '
                          'remembering their positional order.',
               'examples': [{'title': 'Positional and label-based',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'data = np.arange(12).reshape(4, 3)\n'
                                     'locs = ["IA", "IL", "IN"]\n'
                                     'times = pd.date_range("2000-01-01", periods=4)\n'
                                     'foo = xr.DataArray(data, coords=[times, locs], dims=["time", "space"])\n'
                                     '\n'
                                     'print(foo[0, 1].item())                         # positional [i, j]\n'
                                     'print(foo.isel(time=0, space=1).item())         # positional by dimension name\n'
                                     'print(foo.sel(space="IL", time="2000-01-01").item())  # label based\n',
                             'note': '`isel` selects by integer position; `sel` by coordinate label.'}]},
              {'heading': 'Indexing with dimension names',
               'content': 'xarray supports four kinds of indexing, but the most useful is `.sel()`. You can select a '
                          'subset with a boolean condition built from a variable:\n'
                          '\n'
                          "`Dataset.sel(dim_name=(Dataset.variable_name == 'value'))`",
               'examples': [{'title': 'Subset to HG4 and HG5',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     '# You can use & for AND, | for OR\n'
                                     'sub = ds["genotype"].sel(samples=((ds.sample_id == "HG4") | (ds.sample_id == '
                                     '"HG5")))\n'
                                     'print(sub.shape)\n',
                             'note': ''}]},
              {'heading': 'Concatenate',
               'content': 'To combine arrays use `concat`. It takes an iterable of DataArray or Dataset objects and a '
                          'dimension name, and concatenates along that dimension: `xr.concat([arr1, arr2], '
                          "dim='<dimension>')`.\n"
                          '\n'
                          "Let's say we want to append the genotype of a new variant: first create a `new_gen` "
                          'DataArray, then concatenate it to `ds.genotype`.',
               'examples': [{'title': 'Concatenate a new variant',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], '
                                     'dims=("samples", "homolog"))\n'
                                     'out = xr.concat([ds.genotype, new_gen], dim="variants")\n'
                                     'print(ds.genotype.shape, "->", out.shape)\n',
                             'note': ''}]},
              {'heading': 'Merge',
               'content': 'To combine variables and coordinates between multiple DataArray and/or Dataset objects use '
                          '`merge()`. It accepts a list of Datasets, DataArrays or dictionaries convertible to '
                          'DataArrays.\n'
                          '\n'
                          "Remember the height Dataset made from a DataFrame? Let's combine it with `ds`. Both share "
                          'the dimension `samples`, so xarray merges them along it automatically.',
               'examples': [{'title': 'Merge two Datasets',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '})\n'
                                     '\n'
                                     'df = pd.DataFrame({"sample_id": sample_id, "height": height})\n'
                                     'h = df.to_xarray().set_index({"index": "sample_id"}).rename({"index": '
                                     '"samples"})\n'
                                     'combined_ds = xr.merge([ds, h])\n'
                                     'print(list(combined_ds.data_vars))\n'
                                     'print(combined_ds.height.values.tolist())\n',
                             'note': ''}]},
              {'heading': 'Masking with where',
               'content': 'Indexing usually returns a subset of the data. Sometimes you want an object with the same '
                          'shape as the original, but with some elements *masked* (converted to null values, `nan`). '
                          'Use `where()`. By default masked values become `nan`.\n'
                          '\n'
                          'Here we mask samples with height not above 170.',
               'examples': [{'title': 'Mask samples with where',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'masked = ds.where(ds.height > 170)\n'
                                     'print(masked.height.values)\n'
                                     'print(masked.genotype.shape)\n',
                             'note': ''}]},
              {'heading': 'Masked-based indexing and filtering',
               'content': "You can filter along dimensions with a condition - the equivalent of `df.loc[df['x'] > 0]` "
                          'in pandas - even on several dimensions at once. First create a mask of booleans, then apply '
                          'it with `.sel()`.',
               'examples': [{'title': 'Filter with a mask',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'mask = ds.height > 170\n'
                                     'print(mask.values)\n'
                                     'subset = ds.sel(samples=mask)\n'
                                     'print(subset.sample_id.values.tolist())\n',
                             'note': ''}]},
              {'heading': 'Selecting values with isin',
               'content': 'To check whether elements equal one value use `==` (e.g. `arr == 3`). To check several '
                          'values use `isin()`:',
               'examples': [{'title': '== and isin',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print((ds.variant_id == "rs1").values.tolist())\n'
                                     'print(ds.variant_id.isin(["rs1", "rs3"]).values.tolist())\n',
                             'note': ''}]},
              {'heading': 'Applying logical operators in DataArrays using .any() and .all() functions',
               'content': 'The two most common logical operators are AND and OR. AND is True only if *all* conditions '
                          'are True; OR is True as soon as *any* is True.\n'
                          '\n'
                          'To check that a condition holds for all values along a dimension use `.all(dim=...)` (like '
                          'AND); to check that it holds for at least one use `.any(dim=...)` (like OR).',
               'examples': [{'title': 'all() and any()',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print((ds.height > 170).all(dim="samples").item())  # do all samples exceed '
                                     '170?\n'
                                     'print((ds.height > 170).any(dim="samples").item())  # does any sample exceed '
                                     '170?\n',
                             'note': ''}]},
              {'heading': 'Assigning values with indexing',
               'content': 'To assign values to a portion of a DataArray, use `xr.where(condition, x, y)`: `x` is used '
                          'where the condition is True and `y` where it is False.\n'
                          '\n'
                          'For instance, assign genotype `[0, 0]` at variant `rs2` for samples with height > 170. '
                          'First build a Boolean mask, then use `xr.where`.',
               'examples': [{'title': 'Assign with xr.where',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'mask = (ds.height > 170) & (ds.variant_id == "rs2")\n'
                                     'ds["genotype"] = xr.where(mask, xr.DataArray([0, 0], dims="homolog"), '
                                     'ds.genotype)\n'
                                     '# double check the assignment\n'
                                     'print(ds["genotype"].sel(samples=ds.height > 170, variants=(ds.variant_id == '
                                     '"rs2")).values.tolist())\n',
                             'note': ''}]},
              {'heading': 'Creating a new DataArray based on existing variables in a dataset',
               'content': "Let's create a new variant whose genotype is based on the height of samples. We make a "
                          'Boolean mask of shape `(samples)` for each genotype class (homozygous reference, '
                          'heterozygous, homozygous alternate), then use `xr.where` repeatedly. A placeholder `-1` is '
                          'given when the condition is false and replaced in the later calls. The small arrays are '
                          'given the dimension name `homolog` (otherwise xarray would call it `dim_0`, and you would '
                          'have to `rename` it to avoid dimension conflicts when concatenating).',
               'examples': [{'title': 'Build the new genotype',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'filter_hom_ref = ds.height >= 170\n'
                                     'filter_het = (ds.height < 170) & (ds.height > 165)\n'
                                     'filter_hom_alt = ds.height <= 165\n'
                                     '\n'
                                     'new_gen = xr.where(filter_hom_ref, xr.DataArray([0, 0], dims="homolog"), -1)\n'
                                     'new_gen = xr.where(filter_het, xr.DataArray([0, 1], dims="homolog"), new_gen)\n'
                                     'new_gen = xr.where(filter_hom_alt, xr.DataArray([1, 1], dims="homolog"), '
                                     'new_gen)\n'
                                     'print(new_gen.dims)\n'
                                     'print(new_gen.values.tolist())\n',
                             'note': "The notebook's `filter_het` mixes `&` with a chained comparison; here the "
                                     'parentheses are explicit so each class is exact.'},
                            {'title': 'Concatenate to the original',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'filter_hom_ref = ds.height >= 170\n'
                                     'new_gen = xr.where(filter_hom_ref, xr.DataArray([0, 0]), xr.DataArray([1, 1], '
                                     'dims="homolog"))\n'
                                     'updated_genotype = xr.concat([ds["genotype"], new_gen], dim="variants")\n'
                                     'print(updated_genotype.shape)\n',
                             'note': ''}]},
              {'heading': 'Putting the updated variable back into the Dataset',
               'content': "It is a little tricky to put `updated_genotype` back into the Dataset: the dataset's "
                          'dimensions are fixed, so assigning an array with 11 variants over one with 10 raises a '
                          'dimension-mismatch error. This is by design, since `variant_id` has length 10 on the '
                          '`variants` dimension.\n'
                          '\n'
                          'The workaround: make a deep copy (`copy(deep=True)`, so changes do not touch the original), '
                          "drop every variable on the `variants` dimension with `drop_dims('variants')`, then add the "
                          'updated variables by dictionary assignment. We also create `updated_variant_id` with the '
                          'new variant named `rs11`.',
               'examples': [{'title': 'Add variant rs11',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'new_gen = xr.DataArray([[0, 0], [1, 0], [0, 0], [1, 1], [0, 0], [0, 1]], '
                                     'dims=("samples", "homolog"))\n'
                                     'updated_genotype = xr.concat([ds["genotype"], new_gen], dim="variants")\n'
                                     'updated_variant_id = xr.concat([ds["variant_id"], xr.DataArray("rs11")], '
                                     'dim="variants")\n'
                                     '\n'
                                     'new_ds = ds.copy(deep=True)\n'
                                     'new_ds = new_ds.drop_dims("variants")\n'
                                     'new_ds["genotype"] = updated_genotype\n'
                                     'new_ds["variant_id"] = updated_variant_id\n'
                                     'print(new_ds.sizes["variants"], ds.sizes["variants"])\n'
                                     'print(new_ds.variant_id.values[-1])\n',
                             'note': ''}]},
              {'heading': 'Aggregation',
               'content': 'Aggregation methods take a `dim` argument instead of `axis`, which gives intuitive syntax '
                          'for operations along particular dimensions, e.g. `.sum(dim=...)`, `.mean(dim=...)`, '
                          '`.std(dim=...)`.',
               'examples': [{'title': 'sum and mean',
                             'code': 'import numpy as np\n'
                                     'import pandas as pd\n'
                                     'import xarray as xr\n'
                                     '\n'
                                     'sample_id = np.array(["HG1", "HG2", "HG3", "HG4", "HG5", "HG6"])\n'
                                     'variant_id = np.array(["rs1", "rs2", "rs3", "rs4", "rs5", "rs6", "rs7", "rs8", '
                                     '"rs9", "rs10"])\n'
                                     '# fixed genotype data: 6 samples, 10 variants, ploidy 2\n'
                                     'genotype = (np.arange(120).reshape(6, 10, 2) * 7 // 3) % 2\n'
                                     'height = np.array([172, 165, 178, 170, 181, 168])\n'
                                     'ds = xr.Dataset({\n'
                                     '    "sample_id": (["samples"], sample_id),\n'
                                     '    "variant_id": (["variants"], variant_id),\n'
                                     '    "genotype": (["samples", "variants", "homolog"], genotype),\n'
                                     '    "height": (["samples"], height),\n'
                                     '})\n'
                                     '\n'
                                     'print(ds.height.sum(dim="samples").item())\n'
                                     'print(ds.height.mean(dim="samples").item())\n'
                                     'print(ds.genotype.sum(dim=["variants", "homolog"]).values.tolist())  # alt '
                                     'alleles per sample\n',
                             'note': ''}]},
              {'heading': 'Further Reading',
               'content': '* [Xarray documentation - Overview: Why '
                          'xarray?](https://docs.xarray.dev/en/stable/getting-started-guide/why-xarray.html)\n'
                          '* [Xarray - Data '
                          'structures](https://docs.xarray.dev/en/stable/user-guide/data-structures.html)\n'
                          '* [Xarray - Indexing and selecting '
                          'data](https://docs.xarray.dev/en/stable/user-guide/indexing.html)\n'
                          '* [Xarray - Computation](https://docs.xarray.dev/en/stable/user-guide/computation.html)',
               'examples': []}]}
