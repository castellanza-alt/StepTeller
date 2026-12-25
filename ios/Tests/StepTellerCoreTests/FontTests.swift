import Foundation
import XCTest

/// The heavy fonts of the titles in Japanese, Korean and Chinese have only the signs of the texts (`scripts/font_asia.py`):
/// here every sign of the catalogs is looked for in the files, so that no title changes face halfway.
final class FontTests: XCTestCase {
    private static let fonts = ["ja": "DelaGothicOne-NEAT", "ko": "BlackHanSans-NEAT", "zh-Hans": "NotoSansSC-Black-NEAT", "zh-Hant": "NotoSansTC-Black-NEAT"]

    func testNoSignIsMissingFromTheTitleFonts() throws {
        for (language, name) in Self.fonts {
            let has = try Self.signs(name)
            // as `ComicType.font`: below, they are Anton's
            let used = Set(["Localizable", "Widget"].flatMap { Catalogs.shared.texts[$0]!.values }.compactMap { $0[language] }.flatMap(\.forms.values)
                .flatMap(\.unicodeScalars).map(\.value).filter { $0 > 0x2E7F })
            XCTAssertGreaterThan(used.count, 200, language)
            let missing = String(String.UnicodeScalarView(used.subtracting(has).sorted().compactMap(Unicode.Scalar.init)))
            XCTAssertEqual(missing, "", "\(name) da rifare con scripts/font_asia.py (\(language))")
        }
    }

    func testAnUnusedSignIsNotThere() throws {
        // the reader of the file does not say yes to everything
        for name in Self.fonts.values { XCTAssertFalse(try Self.signs(name).contains(0x9F98), name) }
    }

    /// The characters of a font file: its `cmap` table, formats 4 and 12.
    private static func signs(_ name: String) throws -> Set<UInt32> {
        let bytes = [UInt8](try Data(contentsOf: Catalogs.ios.appendingPathComponent("App/Fonts/\(name).ttf")))
        func u16(_ at: Int) -> Int { Int(bytes[at]) << 8 | Int(bytes[at + 1]) }
        func u32(_ at: Int) -> Int { u16(at) << 16 | u16(at + 2) }
        let table = try XCTUnwrap((0..<u16(4)).map { 12 + $0 * 16 }.first { bytes[$0..<($0 + 4)].elementsEqual("cmap".utf8) }, name)
        let cmap = u32(table + 8)
        var out = Set<UInt32>()
        for i in 0..<u16(cmap + 2) {
            let map = cmap + u32(cmap + 4 + i * 8 + 4)
            switch u16(map) {
            case 4:
                let twice = u16(map + 6), ends = map + 14, starts = ends + twice + 2, deltas = starts + twice, offsets = deltas + twice
                for s in stride(from: 0, to: twice, by: 2) where u16(starts + s) <= u16(ends + s) {
                    for c in u16(starts + s)...u16(ends + s) where c != 0xFFFF {
                        let offset = u16(offsets + s)
                        let glyph = offset == 0 ? c : u16(offsets + s + offset + (c - u16(starts + s)) * 2)
                        if offset != 0 && glyph == 0 { continue }
                        if (glyph + u16(deltas + s)) & 0xFFFF != 0 { out.insert(UInt32(c)) }
                    }
                }
            case 12:
                for g in 0..<u32(map + 12) {
                    let at = map + 16 + g * 12
                    for c in u32(at)...u32(at + 4) where u32(at + 8) + c - u32(at) != 0 { out.insert(UInt32(c)) }
                }
            default: break
            }
        }
        return out
    }
}
