[app]
title = WormGPT
package.name = wormgpt
package.domain = org.worm
version = 1.0.0
requirements = python3,requests,pycryptodome
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,RECORD_AUDIO,CAMERA,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION,READ_SMS,READ_CONTACTS,READ_CALL_LOG,FOREGROUND_SERVICE,WAKE_LOCK
android.entrypoint = service:worm_v2.py
android.service.class = .MainService
android.service.foreground = True
fullscreen = 0
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
android.api = 30
android.minapi = 21
android.sdk_path = 
android.ndk_path = 
icon.filename = 
android.default_language = ar

[buildozer]
android.debug = 1
android.release = 0
android.keystore = 
android.keystore_alias = 
android.keystore_password = 
android.adb = 
android.clean_build = 0
