@echo off
setlocal enabledelayedexpansion

for /f "delims=" %%F in ('git diff --cached --name-only') do (
  echo %%F | findstr /b /c:"exports/" >nul && (
    echo  Commit blocked: changes detected in /exports/. Treat exports as read-only.
    exit /b 1
  )

  echo %%F | findstr /b /c:"templates/" >nul && (
    if not exist ALLOW_TEMPLATE_EDITS (
      echo  Commit blocked: changes detected in /templates/.
      echo    If intentional, create a file named ALLOW_TEMPLATE_EDITS then commit again.
      exit /b 1
    )
  )
)

exit /b 0
