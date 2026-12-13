# Agrega un objetivo de pruebas de interfaz (solo para el flujo de prueba en simulador).
require 'xcodeproj'
proj_path = 'ios/App/App.xcodeproj'
proj = Xcodeproj::Project.open(proj_path)
app = proj.targets.find { |t| t.name == 'App' }
t = proj.new_target(:ui_test_bundle, 'AppUITests', :ios, '15.0')
grp = proj.main_group.find_subpath('AppUITests', true)
grp.set_source_tree('<group>')
grp.set_path('AppUITests')
ref = grp.new_reference('VentanaNombreUITests.swift')
t.add_file_references([ref])
t.add_dependency(app)
t.build_configurations.each do |c|
  bs = c.build_settings
  bs['TEST_TARGET_NAME'] = 'App'
  bs['PRODUCT_NAME'] = '$(TARGET_NAME)'
  bs['PRODUCT_MODULE_NAME'] = 'AppUITests'
  bs['SWIFT_VERSION'] = '5.0'
  bs['PRODUCT_BUNDLE_IDENTIFIER'] = 'com.aryvault.app.uitests'
  bs['GENERATE_INFOPLIST_FILE'] = 'YES'
  bs['IPHONEOS_DEPLOYMENT_TARGET'] = '15.0'
  bs['TARGETED_DEVICE_FAMILY'] = '1,2'
  bs['CODE_SIGN_STYLE'] = 'Automatic'
end
attrs = proj.root_object.attributes['TargetAttributes'] ||= {}
attrs[t.uuid] = { 'TestTargetID' => app.uuid, 'CreatedOnToolsVersion' => '15.0' }
proj.save
scheme = Xcodeproj::XCScheme.new
scheme.configure_with_targets(app, t)
scheme.test_action.build_configuration = 'Debug'
scheme.save_as(proj_path, 'AppUITest', true)
puts 'Objetivo AppUITests agregado'
