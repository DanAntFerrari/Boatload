import AppKit
let app=NSApplication.shared
app.setActivationPolicy(.accessory)
let home=FileManager.default.homeDirectoryForCurrentUser
let base=home.appendingPathComponent(".local/share/boatload")
class Panel:NSObject {
 let item=NSStatusBar.system.statusItem(withLength:NSStatusItem.variableLength)
 var busy=false
 func row(_ m:NSMenu,_ text:String,_ action:Selector?=nil){
  let x=NSMenuItem(title:text,action:action,keyEquivalent:"")
  x.target=self;m.addItem(x)
 }
 func draw(_ s:String){
  let m=NSMenu()
  row(m,"BOATLOAD   /   SPAZIO     ·     09:00   18:00")
  for line in s.split(separator:"\n"){
   if line.hasPrefix("#"){m.addItem(.separator());row(m,String(line.dropFirst()));continue}
   let v=line.split(separator:"\t")
   if v.count != 2 {continue}
   let x=NSMenuItem()
   let a=NSMutableAttributedString(string:String(v[0]),attributes:[.font:NSFont.systemFont(ofSize:13),.foregroundColor:NSColor.labelColor])
   let style=NSMutableParagraphStyle()
   style.tabStops=[NSTextTab(textAlignment:.right,location:355)]
   a.append(NSAttributedString(string:"\t"+String(v[1]),attributes:[.font:NSFont.monospacedDigitSystemFont(ofSize:12,weight:.medium),.foregroundColor:NSColor.labelColor]))
   a.addAttribute(.paragraphStyle,value:style,range:NSRange(location:0,length:a.length))
   x.attributedTitle=a;m.addItem(x)
  }
  m.addItem(.separator())
  row(m,"Aggiorna dati",#selector(refresh))
  row(m,"Apri Boatload",#selector(folder))
  row(m,"Apri registri",#selector(logs))
  row(m,"Esci dalla barra dei menu",#selector(quit))
  item.menu=m
 }
 @objc func folder(){NSWorkspace.shared.open(home.appendingPathComponent("Downloads/boatload"))}
 @objc func logs(){NSWorkspace.shared.open(base)}
 @objc func quit(){app.terminate(nil)}
 @objc func refresh(){
  if busy{return};busy=true
  DispatchQueue.global().async{
   let p=Process(), pipe=Pipe()
   p.executableURL=URL(fileURLWithPath:"/usr/bin/python3")
   p.arguments=["-IB",base.appendingPathComponent("dashboard.py").path]
   p.standardOutput=pipe
   var s="Errore\tControllare accesso"
   do {try p.run();let data=pipe.fileHandleForReading.readDataToEndOfFile();p.waitUntilExit()
    if p.terminationStatus==0 {s=String(decoding:data,as:UTF8.self)}
   }catch{}
   let result=s
   try? result.write(to:base.appendingPathComponent("stato-menu.txt"),atomically:true,encoding:.utf8)
   DispatchQueue.main.async{self.busy=false;self.draw(result)}
  }
 }
 func start(){
  item.button?.image=NSImage(systemSymbolName:"shippingbox.fill",accessibilityDescription:"Boatload")
  item.button?.toolTip="Boatload e Spazio"
  draw("Boatload\tAggiornamento…");refresh()
  for h in [9,18] {schedule(h)}
 }
 func schedule(_ h:Int){
  let next=Calendar.current.nextDate(after:Date(),matching:DateComponents(hour:h,minute:3),matchingPolicy:.nextTime)!
  Timer.scheduledTimer(withTimeInterval:next.timeIntervalSinceNow,repeats:false){_ in self.refresh();self.schedule(h)}
 }
}
let panel=Panel()
panel.start()
app.run()
