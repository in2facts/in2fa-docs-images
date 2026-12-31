# Generator scripts for the excel-dynamic-array-functions figures

These Python scripts write the SVG figures in the parent folder. They are kept so that a figure
can be changed and regenerated later. They are not uploaded to the blob.

## Usage

Most scripts share the in2Facts house style in `house.py`. Run them from this folder:

```
python vstack.py ../vstack.svg .
```

The first argument is the output SVG, the second the folder that holds `house.py`.

Check the result before uploading:

```
python -c "import sys,xml.dom.minidom as m; m.parse(sys.argv[1]); print('valid')" ../vstack.svg
```

Then render it in headless Chrome to look at it (1200 × 680), using a small HTML page that shows the SVG
in an `<img>`:

```
chrome --headless=new --disable-gpu --allow-file-access-from-files --screenshot=out.png --window-size=1200,680 file:///.../page.html
```

Remember to write `&` as `&amp;` in any text: an unescaped `&` makes the SVG invalid.

## Script → figure

| Script | Figure |
|---|---|
| a10_build.py | assignment10-step-by-step.svg |
| appendix.py | appendix.svg |
| at.py | implicit-intersection.svg |
| audience.py | who-is-this-for.svg |
| broadcast.py | broadcasting.svg |
| cheatsheet.py | cheat-sheet.svg |
| choosecols.py | choosecols.svg |
| chooserows.py | chooserows.svg |
| combine.py | combining-without-errors.svg |
| consolidation.py | consolidation-case.svg |
| cse_iter.py | cse-aggregation-after-iteration.svg |
| cse_preselect.py | cse-pre-selection.svg |
| filter.py | filter.svg |
| filter_or.py | filter-or-conditions.svg |
| groupby.py | groupby.svg |
| hstack.py | hstack.svg |
| integration.py | integration-case.svg |
| intro.py | introduction.svg |
| lambda.py | lambda.svg |
| let.py | let.svg |
| let_build.py | let-step-by-step.svg |
| let_vs_lambda.py | let-vs-lambda.svg |
| makearray.py | makearray.svg |
| map.py | map.svg |
| outside_in.py | outside-in.svg |
| part1.py | part1.svg |
| part2.py | part2.svg |
| part3.py | part3.svg |
| part4.py | part4.svg |
| personnel.py | personnel-case.svg |
| pivotby.py | pivotby.svg |
| practice.py | practice-template.svg |
| procedure.py | range-names-three-step-procedure.svg |
| reasons.py | range-names-three-reasons.svg |
| reduce.py | reduce.svg |
| replacechars.py | replacechars.svg |
| scan.py | scan.svg |
| scope.py | range-names-scope.svg |
| shortfall.py | shortfall.svg |
| sort.py | sort.svg |
| sortby.py | sortby.svg |
| spill.py | spill-formula.svg |
| spillop.py | spill-operator.svg |
| textsplit.py | textsplit.svg |
| toplist.py | toplist.svg |
| torow.py | torow-tocol.svg |
| trimrange.py | trimrange.svg |
| udf.py | udf-ytd-relative-vs-lambda.svg (own style, not house.py) |
| unique.py | unique.svg |
| vstack.py | vstack.svg |

Keyboard keys:

- `keys.py <folder>` writes the key badges (ctrl, shift, enter, f3, arrows) into a folder.
- `apple_keys.py <folder>` is a Mac-style variant.
- `inline_keys.py` is a helper that put the key badges into the docs pages.

No script here for: `defined-name-*.svg` and `when-spill-cant-happen.svg`.
