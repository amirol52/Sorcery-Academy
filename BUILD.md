# Build Sorcery Academy 1.9.8

This is a command-line Android project. It builds directly with the SDK tools and needs no Gradle project, server, account or API key. Run commands from the repository root.

## Source map

| Path | Contents |
| --- | --- |
| `assets/index.html` | HTML, CSS, JavaScript, card data, 13 decks, rules, AI, tutorial and local storage |
| `assets/web/` | Offline artwork and transparent home logo |
| `src/games/emberfield/offline/Duel.java` | Native Android WebView activity, asset routing and screen insets |
| `AndroidManifest.xml`, `res/` | Android configuration, label and adaptive launcher icon |
| `build.py` | Java compilation, dex generation, resource packaging, alignment and optional signing |
| `verify.py`, `payload-sha256.json` | Comparison against the original v1.9.8 APK contents |
| `tests/` | Optional Chromium smoke tests and controlled Collection scenarios |

The game source is the editable HTML file itself. No previous release, source-generation scripts or compiled DEX files are needed. The Java wrapper was reconstructed from the released bytecode. The reference toolchain reproduced the original DEX byte for byte.

## Build an unsigned APK

Install Python 3.10+, a JDK (17 or 21), Android SDK Platform 36 and Build Tools 34.0.0. Put Java on PATH. Set `ANDROID_HOME` to the SDK directory containing `platforms` and `build-tools`, or pass that directory with `--sdk`.

```sh
python build.py
```

On Windows, use `py` if that is your Python launcher. Output goes to `build/Sorcery-Academy-1.9.8-unsigned.apk`. The default compiler is javac. Compiler and tool versions can change the packaged bytes.

## Reproduce the reference payload

The verified build used Linux, Java 21, the Android 36 platform, SDK Build Tools 34.0.0 and [Eclipse ECJ 3.38.0](https://repo.maven.apache.org/maven2/org/eclipse/jdt/ecj/3.38.0/ecj-3.38.0.jar). Save the compiler outside the repository. The ECJ JAR used here had SHA-256 `97c566b120009c203a2fc8b291f4a9adbc171cf1ccb70f06f6b4e1828c00ce8e`.

```sh
python build.py --ecj ../ecj-3.38.0.jar
python verify.py
```

The verifier checks 1,174 uncompressed application entries against the original release. It excludes signing metadata and ZIP timestamps. It also accepts a path to an APK. A match establishes payload equality, not signing identity. The whole-file checksum in the release notes applies only to the published signed APK. Expect differences after editing the source.

## Sign a local build

An unsigned APK cannot be installed. For a personal test build, generate your own key outside the repository and keep it private. The tools prompt for passwords.

```sh
keytool -genkeypair -keystore ../academy-test.p12 -storetype PKCS12 -alias academy -keyalg RSA -keysize 3072 -validity 3650
python build.py --keystore ../academy-test.p12
```

The signed output is `build/Sorcery-Academy-1.9.8.apk`. The original signing key is excluded. A new key cannot update the existing published installation. Test on a separate emulator, or change only the manifest package ID for a separate installation. Keep the activity class name unchanged. Do not uninstall a copy with local saves just to try a test build.

## Run the optional tests

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check.py
```

Set `CHROMIUM_PATH` to use an existing Chromium executable. The tests check the home page, deck selection on rotation, workshop navigation, duel startup and 26 Collection scenarios on each side. These checks exercise the web game. They do not test Android installation or every possible interaction.

## Publishing

Use Git or GitHub Desktop to commit the extracted contents, including the hidden Git configuration files. Keep README.md at the repository root. Upload the signed APK separately as a release asset. Keep private keys, passwords, SDK files and generated builds out of Git.

The package contains third-party card images, game text and logos. Verify redistribution permissions before making it public. No third-party rights or software license are granted by this archive.
