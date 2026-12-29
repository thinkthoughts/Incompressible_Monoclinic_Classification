
open Lean
set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let h := env.header
  let some folder ← IO.getEnv "AUDIT_KERNEL" | throwError "missing destination"
  let dir : System.FilePath := folder
  let dest := dir / "closure.partial"
  let out ← IO.FS.Handle.mk dest .write
  let mut receipt : CollectAxioms.State := {}
  let mut executable : Array Name := #[]
  for i in [:h.moduleNames.size+1] do
    let main := i == h.moduleNames.size
    let label := if main then "Audit" else h.moduleNames[i]!.toString
    if main || label.startsWith "MC" then
      let mut ns := 0
      let mut nt := 0
      let mut nu := 0
      let mut np := 0
      let mut na := 0
      let mut privateCount := 0
      let mut internalCount := 0
      let mut privateRuntime := 0
      let mut internalRuntime := 0
      let mut names : Array String := #[]
      let localNames := if main then env.constants.map₂.toList.toArray.map (·.1) else h.moduleData[i]!.constants.map (·.name)
      for name in localNames do
        let some c := env.checked.get.find? name | throwError "missing kernel declaration {name}"
        if c.isUnsafe || c.isPartial then
          if isPrivateName c.name then privateRuntime := privateRuntime + 1
          if c.name.isInternal then internalRuntime := internalRuntime + 1
          if c.isTheorem then throwError "unaccounted theorem {c.name}"
          if c.isUnsafe then nu := nu+1 else np := np+1
          if c.isAxiom then na := na+1
          executable := executable.push c.name
          out.putStrLn (String.intercalate "\t" ["runtime",label,c.name.toString,toString c.isUnsafe,toString c.isPartial,toString c.isAxiom])
        else
          if isPrivateName c.name then privateCount := privateCount + 1
          if c.name.isInternal then internalCount := internalCount + 1
          if c.isAxiom then throwError "new axiom {c.name}"
          names := names.push c.name.toString
          ns := ns + 1
          if c.isTheorem then nt := nt + 1
          let (_, state) := ((CollectAxioms.collect c.name).run env).run receipt
          receipt := state
      out.putStrLn (String.intercalate "\t" (["module",label, toString ns, toString nt, toString nu,
          toString np, toString na] ++ names.toList))
      out.putStrLn (String.intercalate "\t" ["name-flags",label,toString privateCount,toString internalCount,toString privateRuntime,toString internalRuntime])
      if i % 200 == 0 then out.flush
  let mut seen := 0
  for name in receipt.visited do
    let some c := env.checked.get.find? name | throwError "unresolved reference {name}"
    if c.isUnsafe || c.isPartial then throwError "nonlogical dependency {name}"
    seen := seen+1
  out.putStrLn s!"reachable\t{seen}"
  for a in receipt.axioms do
    out.putStrLn ("axiom\t" ++ a.toString)
  let mut full := receipt
  for name in executable do
    let (_, state) := ((CollectAxioms.collect name).run env).run full
    full := state
  let mut count := 0
  for name in full.visited do
    unless (env.checked.get.find? name).isSome do out.putStrLn ("runtime-unresolved\t" ++ name.toString)
    count := count + 1
  out.putStrLn s!"total\t{count}"
  for a in full.axioms do
    if !receipt.visited.contains a then
      let some c := env.checked.get.find? a | throwError "missing axiom {a}"
      if !c.isUnsafe || !c.isAxiom then throwError "unexpected axiom {a}"
      out.putStrLn ("unsafe-only\t" ++ a.toString)
  out.flush
  IO.FS.rename dest (dir / "closure.tsv")
