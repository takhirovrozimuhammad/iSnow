import AppKit

enum ISnowBrand {
    static func image(size: CGFloat, template: Bool = false) -> NSImage {
        let image = NSImage(size: NSSize(width: size, height: size), flipped: false) { rect in
            draw(in: rect, template: template)
            return true
        }
        image.isTemplate = template
        return image
    }

    static func draw(in rect: CGRect, template: Bool = false) {
        NSGraphicsContext.saveGraphicsState()
        defer { NSGraphicsContext.restoreGraphicsState() }

        let inset = rect.width * 0.065
        let tileFrame = rect.insetBy(dx: inset, dy: inset)
        if !template {
            let radius = rect.width * 0.22
            let tile = NSBezierPath(roundedRect: tileFrame, xRadius: radius, yRadius: radius)
            NSGradient(colors: [
                NSColor(srgbRed: 0.035, green: 0.07, blue: 0.17, alpha: 1),
                NSColor(srgbRed: 0.075, green: 0.20, blue: 0.38, alpha: 1),
                NSColor(srgbRed: 0.28, green: 0.57, blue: 0.76, alpha: 1)
            ])?.draw(in: tile, angle: -62)
            let rimWidth = rect.width * 0.012
            let rimFrame = tileFrame.insetBy(dx: rimWidth / 2, dy: rimWidth / 2)
            let rim = NSBezierPath(roundedRect: rimFrame, xRadius: radius - rimWidth / 2,
                                   yRadius: radius - rimWidth / 2)
            NSColor(srgbRed: 0.66, green: 0.85, blue: 1, alpha: 0.42).setStroke()
            rim.lineWidth = rimWidth
            rim.stroke()
        }

        let templateBleed = rect.width * 0.12
        let crystalFrame = template ? rect.insetBy(dx: -templateBleed, dy: -templateBleed) : tileFrame
        let mark = crystal(in: crystalFrame)
        if template {
            NSColor.black.setFill()
            mark.fill()
        } else {
            let iceBlue = NSColor(srgbRed: 0.72, green: 0.90, blue: 1, alpha: 1)
            NSGradient(starting: .white, ending: iceBlue)?.draw(in: mark, angle: -72)
        }
    }

    private static func crystal(in frame: CGRect) -> NSBezierPath {
        // Coordinates follow the approved square artwork, measured from its top left.
        func point(_ x: CGFloat, _ y: CGFloat) -> CGPoint {
            CGPoint(x: frame.minX + frame.width * x / 1254,
                    y: frame.maxY - frame.height * y / 1254)
        }

        let path = NSBezierPath()
        path.move(to: point(156, 858))
        path.curve(to: point(579, 594), controlPoint1: point(330, 754), controlPoint2: point(575, 612))
        path.curve(to: point(401, 619), controlPoint1: point(600, 563), controlPoint2: point(459, 605))
        path.line(to: point(291, 478))
        path.curve(to: point(469, 523), controlPoint1: point(281, 465), controlPoint2: point(439, 484))
        path.curve(to: point(560, 519), controlPoint1: point(500, 555), controlPoint2: point(535, 554))
        path.line(to: point(724, 286))
        path.curve(to: point(712, 422), controlPoint1: point(737, 267), controlPoint2: point(695, 398))
        path.curve(to: point(823, 387), controlPoint1: point(726, 443), controlPoint2: point(798, 401))
        path.curve(to: point(757, 481), controlPoint1: point(805, 408), controlPoint2: point(738, 477))
        path.curve(to: point(1108, 363), controlPoint1: point(781, 491), controlPoint2: point(1010, 396))
        path.curve(to: point(608, 675), controlPoint1: point(932, 463), controlPoint2: point(649, 631))
        path.curve(to: point(806, 639), controlPoint1: point(585, 703), controlPoint2: point(740, 655))
        path.line(to: point(930, 775))
        path.curve(to: point(741, 747), controlPoint1: point(947, 794), controlPoint2: point(787, 770))
        path.curve(to: point(643, 752), controlPoint1: point(707, 724), controlPoint2: point(666, 722))
        path.curve(to: point(505, 938), controlPoint1: point(603, 800), controlPoint2: point(528, 910))
        path.curve(to: point(482, 785), controlPoint1: point(495, 947), controlPoint2: point(488, 822))
        path.curve(to: point(415, 764), controlPoint1: point(479, 751), controlPoint2: point(465, 753))
        path.curve(to: point(156, 858), controlPoint1: point(345, 782), controlPoint2: point(231, 827))
        path.close()
        return path
    }
}
