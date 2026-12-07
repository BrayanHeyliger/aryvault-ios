#!/bin/bash
# iOS nuevo cierra al abrir las apps sin ciclo de vida por escenas (UIScene). Se declara aqui.
PL=ios/App/App/Info.plist
AD=ios/App/App/AppDelegate.swift
PB=/usr/libexec/PlistBuddy
$PB -c "Delete :UIApplicationSceneManifest" $PL 2>/dev/null || true
$PB -c "Add :UIApplicationSceneManifest dict" $PL
$PB -c "Add :UIApplicationSceneManifest:UIApplicationSupportsMultipleScenes bool false" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations dict" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations:UIWindowSceneSessionRoleApplication array" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations:UIWindowSceneSessionRoleApplication:0 dict" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations:UIWindowSceneSessionRoleApplication:0:UISceneConfigurationName string Default Configuration" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations:UIWindowSceneSessionRoleApplication:0:UISceneDelegateClassName string \$(PRODUCT_MODULE_NAME).SceneDelegate" $PL
$PB -c "Add :UIApplicationSceneManifest:UISceneConfigurations:UIWindowSceneSessionRoleApplication:0:UISceneStoryboardFile string Main" $PL
if ! grep -q "class SceneDelegate" "$AD"; then
cat >> "$AD" <<'SW'

class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?
}
SW
fi
echo "--- Info.plist (escenas) ---"; $PB -c "Print :UIApplicationSceneManifest" $PL
echo "--- AppDelegate.swift ---"; head -12 "$AD"; tail -6 "$AD"
