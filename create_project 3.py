import os

files = {
    "project.yml": """name: AimbotTool
options:
  bundleIdPrefix: com.bot
targets:
  AimbotTool:
    type: application
    platform: iOS
    deploymentTarget: "15.0"
    sources: [Sources]
    settings:
      INFOPLIST_FILE: Sources/Info.plist
      PRODUCT_BUNDLE_IDENTIFIER: com.bot.aimtool
      CODE_SIGN_STYLE: Automatic
      CODE_SIGNING_ALLOWED: NO
      CODE_SIGN_IDENTITY: ""
      DEVELOPMENT_TEAM: ""
      IPHONEOS_DEPLOYMENT_TARGET: "15.0"
""",
    "Sources/Info.plist": """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleDevelopmentRegion</key>
    <string>en</string>
    <key>CFBundleExecutable</key>
    <string>$(EXECUTABLE_NAME)</string>
    <key>CFBundleIdentifier</key>
    <string>$(PRODUCT_BUNDLE_IDENTIFIER)</string>
    <key>CFBundleInfoDictionaryVersion</key>
    <string>6.0</string>
    <key>CFBundleName</key>
    <string>$(PRODUCT_NAME)</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0</string>
    <key>CFBundleVersion</key>
    <string>1</string>
    <key>LSRequiresIPhoneOS</key>
    <true/>
    <key>UILaunchScreen</key>
    <dict/>
    <key>UISupportedInterfaceOrientations</key>
    <array>
        <string>UIInterfaceOrientationLandscapeLeft</string>
        <string>UIInterfaceOrientationLandscapeRight</string>
    </array>
    <key>UIRequiredDeviceCapabilities</key>
    <array>
        <string>armv7</string>
    </array>
</dict>
</plist>
""",
    "Sources/AppDelegate.swift": """import UIKit
import SwiftUI

@main
class AppDelegate: UIResponder, UIApplicationDelegate {
    var window: UIWindow?

    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        let window = UIWindow(frame: UIScreen.main.bounds)
        window.rootViewController = UIHostingController(rootView: ContentView())
        self.window = window
        window.makeKeyAndVisible()
        return true
    }
}
""",
    "Sources/ContentView.swift": """import SwiftUI

struct ContentView: View {
    @State private var isBotActive: Bool = false
    @State private var smoothValue: Double = 5.0
    @State private var fovValue: Double = 90.0

    var body: some View {
        ZStack {
            Color.black.opacity(0.8).ignoresSafeArea()
            
            VStack(spacing: 20) {
                Text("Free Fire Menu Overlay")
                    .font(.headline)
                    .foregroundColor(.green)

                Toggle("Enable Aim Tracking", isOn: $isBotActive)
                    .foregroundColor(.white)
                    .padding(.horizontal)

                VStack(alignment: .leading) {
                    Text("Smoothness: \\(String(format: "%.1f", smoothValue))")
                        .foregroundColor(.white)
                    Slider(value: $smoothValue, in: 1.0...20.0)
                }
                .padding(.horizontal)

                VStack(alignment: .leading) {
                    Text("FOV Radius: \\(Int(fovValue))")
                        .foregroundColor(.white)
                    Slider(value: $fovValue, in: 30.0...360.0)
                }
                .padding(.horizontal)

                if isBotActive {
                    Text("Status: Active")
                        .font(.subheadline)
                        .foregroundColor(.green)
                } else {
                    Text("Status: Inactive")
                        .font(.subheadline)
                        .foregroundColor(.red)
                }

                Spacer()
            }
            .padding()
        }
    }
}
""",
    "README.md": """# Free Fire Tool iOS

## Hướng dẫn build IPA qua GitHub Actions:
1. Đẩy mã nguồn này lên GitHub.
2. Vào tab Actions, chọn Build iOS App.
3. Tải file AimbotTool.ipa từ mục Artifacts sau khi hoàn thành.
""",
    ".github/workflows/build-ios.yml": """name: Build iOS App

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build:
    runs-on: macos-latest
    timeout-minutes: 30
    steps:
    - name: Checkout code
      uses: actions/checkout@v4

    - name: Select Xcode Version
      run: sudo xcode-select -s /Applications/Xcode.app

    - name: Install XcodeGen
      run: brew install xcodegen

    - name: Generate Xcode Project
      run: xcodegen generate

    - name: Build App (Unsigned)
      run: |
        xcodebuild -project AimbotTool.xcodeproj \\
                   -scheme AimbotTool \\
                   -sdk iphoneos \\
                   -destination "generic/platform=iOS" \\
                   -configuration Release \\
                   -derivedDataPath BuildData \\
                   CODE_SIGN_IDENTITY="" \\
                   CODE_SIGNING_ALLOWED=NO \\
                   build

    - name: Package IPA
      run: |
        mkdir Payload
        cp -R BuildData/Build/Products/Release-iphoneos/AimbotTool.app Payload/
        zip -r AimbotTool.ipa Payload
        rm -rf Payload

    - name: Upload Artifact
      uses: actions/upload-artifact@v4
      with:
        name: AimbotTool-IPA
        path: AimbotTool.ipa
        if-no-files-found: error
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created: {path}")

print("Done generating project structure.")