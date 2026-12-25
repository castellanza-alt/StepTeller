import Foundation

/// What the app says, as written in its Swift files: string literals and calls, without comments and without `#if DEBUG`.
struct SwiftFile {
    struct Literal { let line: Int, text: String }
    struct Call { let line: Int, name: String, key: String, values: Int, plural: Bool }

    let name: String
    /// The code with the comments, the debug parts and the inside of the literals blanked: same length as the file.
    private let code: [Character]
    private let source: [Character]
    private let spans: [Range<Int>]
    private let lines: [Int]

    static func all(in folders: [String] = ["App", "Shared", "LiveActivity", "Sources"]) throws -> [SwiftFile] {
        try folders.flatMap { folder -> [SwiftFile] in
            let files = FileManager.default.enumerator(at: Catalogs.ios.appendingPathComponent(folder), includingPropertiesForKeys: nil)
            return try (files?.compactMap { $0 as? URL } ?? []).filter { $0.pathExtension == "swift" }
                .map { SwiftFile(name: $0.lastPathComponent, try String(contentsOf: $0, encoding: .utf8)) }
        }
    }

    init(name: String, _ text: String) {
        self.name = name
        var s = Array(Self.release(text)), spans: [Range<Int>] = [], out = s, i = 0
        func at(_ i: Int, _ word: String) -> Bool { i + word.count <= s.count && Array(word) == Array(s[i..<(i + word.count)]) }
        /// From the opening quotes to after the closing ones; literals inside an interpolation are literals too.
        func string(_ start: Int) -> Int {
            let quotes = at(start, "\"\"\"") ? "\"\"\"" : "\""
            var i = start + quotes.count
            while i < s.count, !at(i, quotes) {
                if at(i, "\\(") {
                    var depth = 1
                    i += 2
                    while i < s.count, depth > 0 {
                        if s[i] == "\"" { i = string(i); continue }
                        depth += s[i] == "(" ? 1 : s[i] == ")" ? -1 : 0
                        i += 1
                    }
                } else { i += s[i] == "\\" ? 2 : 1 }
            }
            spans.append((start + quotes.count)..<min(i, s.count))
            return i + quotes.count
        }
        while i < s.count {
            if s[i] == "\"" {
                let end = string(i)
                for k in (i + 1)..<max(i + 1, min(end, s.count) - 1) where s[k] != "\n" { out[k] = " " }
                i = end
            } else if at(i, "//") {
                while i < s.count, s[i] != "\n" { s[i] = " "; out[i] = " "; i += 1 }
            } else if at(i, "/*") {
                while i < s.count, !at(i, "*/") { if s[i] != "\n" { s[i] = " "; out[i] = " " }; i += 1 }
                i += 2
            } else { i += 1 }
        }
        var line = 1
        lines = s.map { c in defer { if c == "\n" { line += 1 } }; return line }
        source = s; code = out; self.spans = spans.sorted { $0.lowerBound < $1.lowerBound }
    }

    /// Without the parts that only the Debug build has; same lines.
    private static func release(_ text: String) -> String {
        var stack: [(debug: Bool, on: Bool)] = []
        return text.components(separatedBy: "\n").map { line in
            let t = line.trimmingCharacters(in: .whitespaces)
            if t.hasPrefix("#if") { stack.append((t.contains("DEBUG"), t != "#if DEBUG")); return "" }
            if t.hasPrefix("#else"), let last = stack.popLast() { stack.append((last.debug, last.debug ? !last.on : true)); return "" }
            if t.hasPrefix("#endif") { _ = stack.popLast(); return "" }
            return stack.allSatisfy { !$0.debug || $0.on } ? line : ""
        }.joined(separator: "\n")
    }

    var literals: [Literal] { spans.filter { !$0.isEmpty }.map { Literal(line: lines[$0.lowerBound], text: String(source[$0])) } }

    /// The keys of `L10n.text("key")`.
    var texts: [String] {
        spans.filter { $0.lowerBound > 11 && String(code[($0.lowerBound - 11)..<$0.lowerBound]) == "L10n.text(\"" }.map { String(source[$0]) }
    }

    /// `Phrase("key", value, value, plural: n)` with the key written there.
    var phrases: [Call] {
        let mark = Array("Phrase(")
        return code.indices.compactMap { start in
            guard start + mark.count < code.count, code[start] == "P", Array(code[start..<(start + mark.count)]) == mark,
                  start == 0 || !(code[start - 1].isLetter || code[start - 1] == ".") else { return nil }
            let open = start + mark.count
            guard code[open] == "\"", let key = spans.first(where: { $0.lowerBound == open + 1 }) else { return nil }
            var depth = 1, i = open, commas: [Int] = []
            while i < code.count, depth > 0 {
                if "([{".contains(code[i]) { depth += 1 } else if ")]}".contains(code[i]) { depth -= 1 } else if code[i] == ",", depth == 1 { commas.append(i) }
                i += 1
            }
            let plural = commas.last.map { String(code[($0 + 1)..<(i - 1)]).trimmingCharacters(in: .whitespacesAndNewlines).hasPrefix("plural:") } ?? false
            return Call(line: lines[start], name: name, key: String(source[key]), values: commas.count - (plural ? 1 : 0), plural: plural)
        }
    }
}
