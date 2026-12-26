import os

# 1. Crear carpeta drawable
drawable_dir = "app/src/main/res/drawable"
os.makedirs(drawable_dir, exist_ok=True)

# 2. Crear icono vectorial XML (No depende de imágenes PNG, 100% compatible con AAPT)
icon_xml = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#1F6FEB"
        android:pathData="M0,0h108v108h-108z"/>
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M30,30h48v48h-48z"/>
    <path
        android:fillColor="#58A6FF"
        android:pathData="M38,38h32v32h-32z"/>
</vector>
"""

with open(f"{drawable_dir}/ic_launcher.xml", "w", encoding="utf-8") as f:
    f.write(icon_xml)

# 3. Actualizar AndroidManifest.xml para usar el icono drawable
manifest_path = "app/src/main/AndroidManifest.xml"
manifest_content = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />

    <application
        android:allowBackup="true"
        android:icon="@drawable/ic_launcher"
        android:label="@string/app_name"
        android:supportsRtl="true"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
        <activity
            android:name="com.miempresa.miapp.MainActivity"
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

with open(manifest_path, "w", encoding="utf-8") as f:
    f.write(manifest_content)

print("✅ Icono XML y AndroidManifest reparados correctamente.")
