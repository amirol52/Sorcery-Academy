package games.emberfield.offline;

import android.app.Activity;
import android.os.*;
import android.view.WindowInsets;
import android.webkit.*;
public class Duel extends Activity {
    WebView game;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        game = new WebView(this);
        game.setBackgroundColor(0xff101820);
        android.widget.FrameLayout root = new android.widget.FrameLayout(this);
        root.setBackgroundColor(0xff101820);
        root.addView(game);
        root.setOnApplyWindowInsetsListener((view, insets) -> {
            if (Build.VERSION.SDK_INT >= 30) {
                android.graphics.Insets p = insets.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                view.setPadding(p.left, p.top, p.right, p.bottom); return WindowInsets.CONSUMED;
            }
            return insets;
        });
        setContentView(root);
        WebSettings settings = game.getSettings();
        settings.setJavaScriptEnabled(true); settings.setDomStorageEnabled(true); settings.setAllowContentAccess(false); settings.setAllowFileAccess(false); settings.setBuiltInZoomControls(true); settings.setDisplayZoomControls(false); settings.setUseWideViewPort(true);
        game.setWebChromeClient(new WebChromeClient());
        game.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) { return true; }
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                String path = request.getUrl().getPath();
                if ("appassets.androidplatform.net".equals(request.getUrl().getHost()) && path != null && !path.contains("..") && (path.equals("/index.html") || path.startsWith("/web/"))) try {
                    boolean html = path.endsWith(".html"); return new WebResourceResponse(html ? "text/html" : "image/webp", html ? "UTF-8" : null, getAssets().open(path.substring(1))); } catch (java.io.IOException ignored) { }
                // Missing and non-local resources return an empty response.
                return new WebResourceResponse("text/plain", "UTF-8", null);
            } });
        game.loadUrl("https://appassets.androidplatform.net/index.html");
    }
    @Override public void onBackPressed() { moveTaskToBack(true); }
}
