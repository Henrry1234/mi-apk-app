import os, glob

# Detectar el package name actual
build_file = "app/build.gradle"
package = "com.miempresa.miapp"
if os.path.exists(build_file):
    with open(build_file, "r") as f:
        content = f.read()
        for line in content.splitlines():
            if "namespace" in line or "applicationId" in line:
                parts = line.split('"')
                if len(parts) >= 2:
                    package = parts[1]
                    break

package_path = package.replace(".", "/")
java_dir = f"app/src/main/java/{package_path}"
os.makedirs(java_dir, exist_ok=True)

print(f"🔧 Reparando proyecto para paquete: {package}")

# 1. MainActivity.java Nativo (Zero dependencias, 100% Android puro)
java_code = f"""package {package};

import android.app.Activity;
import android.os.Bundle;
import android.view.KeyEvent;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {{
    private WebView webView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        
        webView = new WebView(this);
        setContentView(webView);

        WebSettings ws = webView.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setAllowFileAccess(true);
        ws.setLoadWithOverviewMode(true);
        ws.setUseWideViewPort(true);
        ws.setBuiltInZoomControls(false);

        webView.setWebViewClient(new WebViewClient());
        webView.loadUrl("file:///android_asset/index.html");
    }}

    @Override
    public boolean onKeyDown(int keyCode, KeyEvent event) {{
        if (keyCode == KeyEvent.KEYCODE_BACK && webView.canGoBack()) {{
            webView.goBack();
            return true;
        }}
        return super.onKeyDown(keyCode, event);
    }}
}}
"""

with open(f"{java_dir}/MainActivity.java", "w", encoding="utf-8") as f:
    f.write(java_code)

# 2. AndroidManifest.xml Blindado
manifest_code = f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <application
        android:allowBackup="true"
        android:label="@string/app_name"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
        <activity
            android:name="{package}.MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
"""

with open("app/src/main/AndroidManifest.xml", "w", encoding="utf-8") as f:
    f.write(manifest_code)

# 3. app/build.gradle
gradle_code = f"""plugins {{
    id 'com.android.application'
}}

android {{
    namespace '{package}'
    compileSdk 34

    defaultConfig {{
        applicationId '{package}'
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName '1.0'
    }}

    buildTypes {{
        release {{
            minifyEnabled false
        }}
        debug {{
            debuggable true
        }}
    }}

    compileOptions {{
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }}
}}
"""

with open("app/build.gradle", "w", encoding="utf-8") as f:
    f.write(gradle_code)

# 4. GitHub Actions Workflow Robusto
workflow_code = """name: Build APK

on: [push, workflow_dispatch]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v3

      - name: Build with Gradle
        run: gradle :app:assembleDebug --stacktrace

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: MiApp-APK
          path: app/build/outputs/apk/debug/*.apk
"""

os.makedirs(".github/workflows", exist_ok=True)
with open(".github/workflows/build.yml", "w", encoding="utf-8") as f:
    f.write(workflow_code)

print("✅ Todos los archivos han sido reparados y blindados.")
