import Vision
import CoreImage
import Foundation
// pakai: cut <input> <output.png>  -> latar dihapus, ukuran tetap sama
let a = CommandLine.arguments
let h = VNImageRequestHandler(url: URL(fileURLWithPath: a[1]))
let r = VNGenerateForegroundInstanceMaskRequest()
try h.perform([r])
guard let o = r.results?.first else { fatalError("tidak ada subjek") }
let b = try o.generateMaskedImage(ofInstances: o.allInstances, from: h, croppedToInstancesExtent: false)
let i = CIImage(cvPixelBuffer: b)
try CIContext().writePNGRepresentation(of: i, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print(o.allInstances.count, i.extent)
