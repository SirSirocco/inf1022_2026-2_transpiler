# transpiler

## 0 arg

| case | expected | passed |
| --- | --- | --- |
| No arguments | Required argument error | yes |

## 1 arg

| case                                                 | expected                                          | passed |
| ---------------------------------------------------- | ------------------------------------------------- | ------ |
| With a file that is not `.orq` and no output         | Invalid file error                                | yes    |
| With a `.orq` file that does not exist and no output | File not found                                    | yes    |
| With a valid `.orq` file and no output               | Write it in the current path, with a `.py` suffix | yes    |
| No `.orq` file, with a non-existing output           | Required argument error                           | yes    |
| No `.orq` file, with an existing output              | Required argument error                           | yes    |

## 2 args

| case | expected | passed |
| --- | --- | --- |
| With a valid `.orq` file and a non-existing output | Output path not found error | yes |
| With a valid `.orq` file and an existing output | Write it in the output path, with a `.py` suffix | yes |
