import os, subprocess
os.makedirs("app/src/main/java/com/vrm/app", exist_ok=True)
os.makedirs("app/src/main/assets", exist_ok=True)
os.makedirs("app/src/main/res/mipmap-hdpi", exist_ok=True)
os.makedirs("app/src/main/res/values", exist_ok=True)

open("settings.gradle","w").write('rootProject.name = "VRM"\ninclude \':app\'\n')
open("build.gradle","w").write("""buildscript {
    repositories { google(); mavenCentral() }
    dependencies { classpath 'com.android.tools.build:gradle:8.1.0' }
}
allprojects {
    repositories { google(); mavenCentral() }
}
""")
open("gradle.properties","w").write("org.gradle.jvmargs=-Xmx2048m\nandroid.useAndroidX=true\n")
open("app/build.gradle","w").write("""plugins { id 'com.android.application' }
android {
    namespace 'com.vrm.app'
    compileSdk 34
    defaultConfig {
        applicationId "com.vrm.app"
        minSdk 24
        targetSdk 34
        versionCode 1
        versionName "1.0"
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
""")
open("app/src/main/AndroidManifest.xml","w").write("""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET"/>
    <application android:label="VRM" android:icon="@mipmap/ic_launcher" android:theme="@android:style/Theme.Material.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
    </application>
</manifest>
""")
open("app/src/main/java/com/vrm/app/MainActivity.java","w").write("""package com.vrm.app;
import android.app.Activity; import android.os.Bundle;
import android.webkit.WebView; import android.webkit.WebSettings;
import android.webkit.WebViewClient; import android.webkit.JavascriptInterface;
public class MainActivity extends Activity {
    WebView w;
    @Override protected void onCreate(Bundle b){
        super.onCreate(b);
        w = new WebView(this); setContentView(w);
        WebSettings s = w.getSettings();
        s.setJavaScriptEnabled(true); s.setAllowFileAccess(true);
        w.addJavascriptInterface(new Bridge(), "VRMBridge");
        w.setWebViewClient(new WebViewClient());
        w.loadUrl("file:///android_asset/index.html");
    }
    public class Bridge {
        @JavascriptInterface public String getVersion(){ return "1.0"; }
        @JavascriptInterface public void log(String m){ android.util.Log.d("VRM", m); }
    }
}
""")
open("app/src/main/assets/index.html","w").write("""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
body{background:#0d0d0d;color:#00ff88;font-family:monospace;padding:16px}
</style></head><body><h3>[VRM v1.0]</h3>
<script>document.body.innerHTML += "<br>ready v" + VRMBridge.getVersion();</script>
</body></html>""")
open("app/src/main/res/values/strings.xml","w").write('<resources><string name="app_name">VRM</string></resources>\n')
open("app/src/main/res/mipmap-hdpi/ic_launcher.xml","w").write("""<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#00FF88" android:pathData="M0,0h108v108h-108z"/>
</vector>
""")
subprocess.run(["gradle","wrapper","--gradle-version","8.1.1"], check=True)
subprocess.run(["chmod","+x","gradlew"], check=True)
subprocess.run(["./gradlew","assembleDebug","--no-daemon"], check=True)
print("BUILD DONE")
