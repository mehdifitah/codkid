package com.codekid.app;

import android.content.SharedPreferences;
import android.os.Bundle;
import android.webkit.WebView;
import com.getcapacitor.BridgeActivity;
import java.io.File;

public class MainActivity extends BridgeActivity {
    private static final String PREFS_NAME = "codekid_native_prefs";
    private static final String KEY_CLEANED_VERSION = "cleaned_webview_version";
    private static final int CURRENT_CACHE_EPOCH = 3;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        purgeStaleWebViewServiceWorkerIfNeeded();
        super.onCreate(savedInstanceState);

        try {
            if (this.bridge != null && this.bridge.getWebView() != null) {
                WebView webView = this.bridge.getWebView();
                webView.clearCache(true);
            }
        } catch (Exception ignored) {
            // Non-fatal
        }
    }

    private void purgeStaleWebViewServiceWorkerIfNeeded() {
        try {
            SharedPreferences prefs = getSharedPreferences(PREFS_NAME, MODE_PRIVATE);
            int cleanedVersion = prefs.getInt(KEY_CLEANED_VERSION, 0);
            if (cleanedVersion >= CURRENT_CACHE_EPOCH) {
                return;
            }

            // Clear legacy PWA Service Worker & HTTP caches before Chromium WebView starts
            File dataDir = getApplicationInfo() != null && getApplicationInfo().dataDir != null
                ? new File(getApplicationInfo().dataDir)
                : getFilesDir().getParentFile();

            if (dataDir != null && dataDir.exists()) {
                deleteRecursive(new File(dataDir, "app_webview/Default/Service Worker"));
                deleteRecursive(new File(dataDir, "app_webview/Service Worker"));
                deleteRecursive(new File(dataDir, "app_webview/Default/Cache"));
                deleteRecursive(new File(dataDir, "app_webview/Default/Code Cache"));
                deleteRecursive(new File(dataDir, "cache/WebView"));
            }

            prefs.edit().putInt(KEY_CLEANED_VERSION, CURRENT_CACHE_EPOCH).apply();
        } catch (Exception ignored) {
            // Non-fatal
        }
    }

    private void deleteRecursive(File target) {
        if (target == null || !target.exists()) {
            return;
        }
        if (target.isDirectory()) {
            File[] children = target.listFiles();
            if (children != null) {
                for (File child : children) {
                    deleteRecursive(child);
                }
            }
        }
        target.delete();
    }
}
