import SwiftUI

struct AboutView: View {
    @Environment(\.dismiss) private var dismiss
    private static let version = Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "2.0"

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

            Text("Ekraningizda qor yog‘ishi, qishki effektlar va qor ustaxonasi.")
                .font(.callout)
                .foregroundStyle(.secondary)
                .fixedSize(horizontal: false, vertical: true)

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
