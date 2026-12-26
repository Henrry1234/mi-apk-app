import os

# 1. settings.gradle con repositorios de Google
settings_content = """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "MiApp"
include ':app'
"""

with open("settings.gradle", "w", encoding="utf-8") as f:
    f.write(settings_content)

# 2. build.gradle raíz
root_build = """plugins {
    id 'com.android.application' version '8.2.2' apply false
}
"""

with open("build.gradle", "w", encoding="utf-8") as f:
    f.write(root_build)

# 3. app/build.gradle
app_build = """plugins {
    id 'com.android.application'
}

android {
    namespace 'com.miempresa.miapp'
    compileSdk 34

    defaultConfig {
        applicationId 'com.miempresa.miapp'
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName '1.0'
    }

    buildTypes {
        release {
            minifyEnabled false
        }
        debug {
            debuggable true
        }
    }

    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
"""

with open("app/build.gradle", "w", encoding="utf-8") as f:
    f.write(app_build)

# 4. GitHub Actions Workflow
workflow = """name: Build APK

on: [push, workflow_dispatch]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Java 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Android SDK
        uses: android-actions/setup-android@v3

      - name: Build APK
        run: gradle :app:assembleDebug --no-daemon

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: MiApp-Instalable
          path: app/build/outputs/apk/debug/*.apk
"""

os.makedirs(".github/workflows", exist_ok=True)
with open(".github/workflows/build.yml", "w", encoding="utf-8") as f:
    f.write(workflow)

print("✅ Archivos de Gradle y Repositorios configurados correctamente.")
