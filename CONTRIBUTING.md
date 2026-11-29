# Contributing

Issues and pull requests are welcome. This page says what a useful one looks like.

## Reporting an error in the data

Use the data error template. Name the file, the record folder, the city and the row or unit id, and say which value you expected and where that value comes from.

## Reporting a licence or attribution problem

Use the licence template, or write to phi.bui@nyu.edu. A provider who reads its terms differently from this release will get a correction or a removal of the rows. Such reports are answered first.

## Before you open a pull request

1. Run the check: `python scripts/check_release.py`. It uses the standard library only.
2. Keep each row in the folder that its `licence_record` column names. A row never moves between records without a reading of the source licence in the pull request.
3. Add the attribution line of any new source to the `NOTICE.md` of its folder.

## What will not be merged

Trip records, addresses or person records. Rows from a source whose terms bar a stand-alone dataset. A row or outline without a stated source and licence.
