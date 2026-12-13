import XCTest

// Prueba en simulador: abre la ventana del nombre (antes y despues) con el teclado real,
// guarda capturas en el tiempo y mide si el teclado tapa el campo de texto.
final class VentanaNombreUITests: XCTestCase {
    let dir = ProcessInfo.processInfo.environment["SHOTS_DIR"] ?? "/tmp/avshots"

    func shot(_ name: String) {
        try? FileManager.default.createDirectory(atPath: dir, withIntermediateDirectories: true)
        let png = XCUIScreen.main.screenshot().pngRepresentation
        try? png.write(to: URL(fileURLWithPath: dir + "/" + name + ".png"))
    }

    func medir(_ app: XCUIApplication, _ tag: String, _ t: Double) {
        let f = app.textFields.firstMatch
        let g = app.buttons["Guardar"]
        let k = app.keyboards.firstMatch
        let ff = f.exists ? f.frame : .zero
        let gf = g.exists ? g.frame : .zero
        let kf = k.exists ? k.frame : .zero
        let tapado = kf != .zero && ff != .zero && ff.maxY > kf.minY
        let s = String(format: "MEDIDA %@ t=%.2f campo_y=%.0f campo_abajo=%.0f guardar_abajo=%.0f teclado_arriba=%.0f pantalla=%.0f tapado=%@",
                       tag, t, ff.minY, ff.maxY, gf.maxY, kf == .zero ? CGFloat(-1) : kf.minY, app.frame.height, tapado ? "SI" : "NO")
        print(s)
    }

    func probar(_ app: XCUIApplication, _ boton: String, _ tag: String) {
        let b = app.buttons[boton]
        XCTAssertTrue(b.waitForExistence(timeout: 90), "no aparece \(boton)")
        // calentamiento: abrir y cerrar una vez para que la app este lista
        for _ in 0..<4 {
            b.tap()
            if app.textFields.firstMatch.waitForExistence(timeout: 3) { break }
        }
        app.terminate(); app.launch()
        XCTAssertTrue(b.waitForExistence(timeout: 90), "no aparece \(boton)")
        Thread.sleep(forTimeInterval: 3.0)
        for intento in 1...3 {
            shot("\(tag)_00")
            b.tap()
            let t0 = Date()
            var i = 1
            for t in [0.1, 0.3, 0.6, 1.0, 2.0] {
                let w = t - Date().timeIntervalSince(t0)
                if w > 0 { Thread.sleep(forTimeInterval: w) }
                let real = Date().timeIntervalSince(t0)
                shot(String(format: "%@_%02d_%03d", tag, i, Int(real * 100)))
                i += 1
            }
            medir(app, tag, Date().timeIntervalSince(t0))
            if app.textFields.firstMatch.exists { print("ABRIO \(tag) intento \(intento)"); break }
            print("NO ABRIO \(tag) intento \(intento)")
            Thread.sleep(forTimeInterval: 2.0)
        }
        app.terminate()
    }

    func testVentanaNombre() throws {
        continueAfterFailure = true
        let app = XCUIApplication()
        app.launch()
        probar(app, "Probar antes", "antes")
        app.launch()
        probar(app, "Probar despues", "despues")
    }
}
