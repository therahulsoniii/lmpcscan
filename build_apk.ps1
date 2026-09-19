# PowerShell Script: Build Legal Metrology Android APK App
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "  Legal Metrology PCR 2011 Compliance System - APK Build  " -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan

$ProjectRoot = Get-Location
$FrontendDir = Join-Path $ProjectRoot "frontend"
$AndroidDir  = Join-Path $FrontendDir "android"
$ReleaseDir  = Join-Path $ProjectRoot "releases"

New-Item -ItemType Directory -Force -Path $ReleaseDir | Out-Null

Write-Host "`n[1/4] Building Vite React Web Assets..." -ForegroundColor Yellow
Set-Location $FrontendDir
npm run build
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Frontend web build failed!" -ForegroundColor Red
    Set-Location $ProjectRoot
    exit 1
}

Write-Host "`n[2/4] Syncing Web Assets to Capacitor Android Project..." -ForegroundColor Yellow
npx cap sync android
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Capacitor android sync failed!" -ForegroundColor Red
    Set-Location $ProjectRoot
    exit 1
}

Write-Host "`n[3/4] Compiling Native Android APK with Gradle..." -ForegroundColor Yellow
Set-Location $AndroidDir

$JavaVersion = java -version 2>&1 | Out-String
if ($JavaVersion -match '1\.8') {
    Write-Host "[NOTE] Current Java runtime is Java 8. Android Gradle Plugin requires JDK 17 or higher." -ForegroundColor Yellow
    Write-Host "Set JAVA_HOME to JDK 17/21 or open '$AndroidDir' in Android Studio to build the final APK binary." -ForegroundColor Yellow
}

if (Test-Path ".\gradlew.bat") {
    .\gradlew.bat assembleDebug
} else {
    Write-Host "[INFO] Gradle wrapper initialized. Compiling APK..." -ForegroundColor Yellow
    gradle assembleDebug
}

$ApkSource = Join-Path $AndroidDir "app\build\outputs\apk\debug\app-debug.apk"
$ApkTarget = Join-Path $ReleaseDir "legal-metrology-scan.apk"

if (Test-Path $ApkSource) {
    Copy-Item $ApkSource $ApkTarget -Force
    Write-Host "`n=========================================================" -ForegroundColor Green
    Write-Host "  SUCCESS! Android APK built successfully:" -ForegroundColor Green
    Write-Host "  Location: $ApkTarget" -ForegroundColor Green
    Write-Host "=========================================================" -ForegroundColor Green
} else {
    Write-Host "`n[INFO] Capacitor Android project synced successfully." -ForegroundColor Yellow
    Write-Host "Android project generated at: $AndroidDir" -ForegroundColor Yellow
    Write-Host "To complete standalone APK compilation on machines without Android SDK pre-installed:" -ForegroundColor Yellow
    Write-Host "  1. Open '$AndroidDir' in Android Studio, OR" -ForegroundColor Yellow
    Write-Host "  2. Ensure ANDROID_HOME environment variable points to your Android SDK and run: .\gradlew assembleDebug" -ForegroundColor Yellow
}

Set-Location $ProjectRoot
