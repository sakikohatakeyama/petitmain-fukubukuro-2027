// 人物・商品の切り抜きマスクを作る（macOS Vision）: mask.swift 入力 出力png
import Vision
import CoreImage
import AppKit
let a=CommandLine.arguments
let h=VNImageRequestHandler(url:URL(fileURLWithPath:a[1]))
let r=VNGenerateForegroundInstanceMaskRequest()
try h.perform([r])
guard let o=r.results?.first else{fatalError("no result")}
print("instances",o.allInstances.count)
let b=try o.generateScaledMaskForImage(forInstances:o.allInstances,from:h)
let ci=CIImage(cvPixelBuffer:b)
try CIContext().writePNGRepresentation(of:ci,to:URL(fileURLWithPath:a[2]),format:.L8,colorSpace:CGColorSpace(name:CGColorSpace.linearGray)!)
