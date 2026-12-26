package com.miempresa.miapp;
import android.app.Activity;
import android.os.Bundle;
import android.view.KeyEvent;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
public class MainActivity extends Activity {
 private WebView w;
 @Override protected void onCreate(Bundle s){
  super.onCreate(s);
  w=new WebView(this); setContentView(w);
  WebSettings ws=w.getSettings();
  ws.setJavaScriptEnabled(true); ws.setDomStorageEnabled(true);
  ws.setAllowFileAccess(true); ws.setLoadWithOverviewMode(true);
  ws.setUseWideViewPort(true); ws.setBuiltInZoomControls(false);
  ws.setMediaPlaybackRequiresUserGesture(false);
  w.setWebViewClient(new WebViewClient());
  w.loadUrl("file:///android_asset/index.html");
 }
 @Override public boolean onKeyDown(int k, KeyEvent e){
  if(k==KeyEvent.KEYCODE_BACK && w.canGoBack()){w.goBack();return true;}
  return super.onKeyDown(k,e);
 }
}