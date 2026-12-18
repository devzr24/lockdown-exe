$ue="C:\Program Files\Epic Games\UE_5.8"
& "$ue\Engine\Build\BatchFiles\RunUAT.bat" BuildCookRun "-project=$env:TEMP\pkgcopy\LockdownExe\LockdownExe.uproject" -noP4 -platform=Win64 -clientconfig=Development -cook -stage -pak -archive "-archivedirectory=C:\Users\6336749\Desktop\Lockdown-Build-C" -skipbuild -nocompile -nocompileeditor -unattended -utf8output "-map=L_MainMenu+L_Night1_3D+L_Night1" > "$env:TEMP\pkg_c.log" 2>&1
"exit $LASTEXITCODE" | Out-File "$env:TEMP\pkg_c.done"
