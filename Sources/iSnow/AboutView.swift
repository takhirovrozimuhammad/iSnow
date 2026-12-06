import SwiftUI

struct AboutView: View {
    @Environment(\.dismiss) private var dismiss
    @State private var showsLicense = false

    private static let upstreamURL = URL(string: "https://github.com/filiphajduch420/iSnow")!
    private static let version = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "2.0"
    private static let license = Bundle.main.url(forResource: "LICENSE", withExtension: nil)
        .flatMap { try? String(contentsOf: $0, encoding: .utf8) }

    var body: some View {
        VStack(alignment: .leading, spacing: 20) {
            HStack(spacing: 14) {
                Image(nsImage: ISnowBrand.image(size: 64))
                    .resizable()
                    .frame(width: 58, height: 58)
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 3) {
                    Text("iSnow")
                        .font(.system(size: 28, weight: .semibold, design: .rounded))
                        .accessibilityAddTraits(.isHeader)
                    Text("Ridzhan DEV nashri · \(Self.version)")
                        .font(.callout)
                        .foregroundStyle(.secondary)
                }
            }

            VStack(alignment: .leading, spacing: 8) {
                Text("Ridzhan DEV")
                    .font(.headline)
                Text("Ushbu nashr uchun yangilangan interfeys, brend grafikasi va qor ustaxonasi tayyorlandi.")
                    .font(.callout)
                    .foregroundStyle(.secondary)
                    .fixedSize(horizontal: false, vertical: true)
            }

            Divider()

            VStack(alignment: .leading, spacing: 10) {
                Text("Asl loyiha")
                    .font(.headline)
                Link(destination: Self.upstreamURL) {
                    Label("iSnow · Filip Hajduch", systemImage: "arrow.up.right")
                }
                .font(.callout)
                if let license = Self.license {
                    DisclosureGroup("MIT litsenziyasi", isExpanded: $showsLicense) {
                        ScrollView {
                            Text(verbatim: license)
                                .font(.system(.caption, design: .monospaced))
                                .foregroundStyle(.secondary)
                                .textSelection(.enabled)
                                .frame(maxWidth: .infinity, alignment: .leading)
                        }
                        .frame(height: 150)
                        .padding(.top, 8)
                    }
                    .font(.callout)
                }
            }

            HStack {
                Spacer()
                Button("Yopish") { dismiss() }
                    .keyboardShortcut(.cancelAction)
                    .buttonStyle(.bordered)
            }
        }
        .padding(25)
        .frame(width: 414)
        .foregroundStyle(.white)
        .background(.regularMaterial)
        .preferredColorScheme(.dark)
        .tint(Color(red: 0.44, green: 0.76, blue: 1))
    }
}
