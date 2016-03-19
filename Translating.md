# How to translate Leanote into other language?

Suppose that you want to add en-dk (the language is English and region is Danmark) to Leanote.

## 1. Add lang file to /messages

Copy all .en-us file to .en-dk, and translate it to Danmark.

## 2. Edit conf/app.conf to add "en-dk"
```
# All supported languages
i18n.languages=en-us,zh-cn,zh-hk,pt-pt,fr-fr,en-dk 
```

## 3. Add lang to tinymce editor

Copy `/public/tinymce/langs/en-us.js` to `/public/tinymce/langs/en-dk.js` and tranlate it.

## 4. Build to generate i18n js file
```
cd PATH-TO-LEANOTE
gulp
```