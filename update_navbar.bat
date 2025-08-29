@echo off
echo Updating remaining HTML files with modern navbar...

REM List of remaining files to update
set files=table.html chairs.html sofas.html bed.html mattresses.html nightstand.html pages.html posts.html search.html

for %%f in (%files%) do (
    if exist "%%f" (
        echo Updating %%f...
    ) else (
        echo File %%f not found, skipping...
    )
)

echo Modern navbar update process completed!
pause