# Export formats for offline reading

### Format 1 — Raw SCL / Structured Text

The user pastes or uploads `.scl`, `.st`, or plain-text PLC code. This is the simplest case.
Parse directly as text. Look for FUNCTION_BLOCK, FUNCTION, ORGANIZATION_BLOCK, DATA_BLOCK
headers to identify block boundaries.

### Format 2 — SIMATIC SD source documents (V21)

TIA Portal V21 can export S7-1200/S7-1500 SCL, LAD, FBD, DB, F-DB, UDT, and
F-UDT content in the text-based SIMATIC Source Document format. Analyze the
`.s7dcl` declaration/code document together with its `.s7res` resources when both
exist. Preserve document paths and identifiers so findings can be traced back.

SIMATIC SD is a source representation, not runtime evidence. In particular, an
SCL block can be exported even when it is not compile-clean; successful export
does not prove a successful compile, download, or PLC behavior.

### Format 3 — SimaticML XML (exported LAD/FBD/SCL)

The user provides `.xml` files exported from TIA Portal. These follow the SimaticML schema.
Key navigation points:

- `<SW.Blocks.FB>`, `<SW.Blocks.FC>`, `<SW.Blocks.OB>`, `<SW.Blocks.DB>` — block type
- `<Interface>` → `<Section Name="Input|Output|InOut|Static|Temp|Constant">` — variable declarations
- `<ObjectList>` → `<CompileUnit>` — individual networks
- `<FlgNet>` inside CompileUnit — LAD/FBD network logic as a directed graph
- `<Access>` elements — variable references with scope and UID
- `<Part>` elements — instructions (contacts, coils, function calls)
- `<Wire>` elements — connections between parts (data/signal flow)
- `<StructuredText>` — SCL compile-unit content, including inline SCL in LAD/FBD
- `<Comment>` — block and network comments (valuable for process context)
- Root block kind (`SW.Blocks.FB`, `SW.Blocks.FC`, `SW.Blocks.OB`, or
  `SW.Blocks.GlobalDB`) and `<AttributeList>` elements such as `<Number>`,
  `<ProgrammingLanguage>`, and `<MemoryLayout>` (Optimized/Standard)

Validate XML against the installed V21 schemas rather than assuming a historical
schema revision. The installed SCL schema is `SW.PlcBlocks.SCL_v4.xsd`; LAD/FBD
and shared interface schemas are separate.

For LAD/FBD analysis, reconstruct the logic flow from the `<FlgNet>` graph:
Parts are nodes, Wires are edges. Follow Powerrail → Contact chain → Coil/Function to
understand each network's behavior.

If a required context item (declarations, UDTs, call paths, tag tables, or hardware
mapping) is not supplied, continue only as a limited review. The final report must
include a context manifest and mark affected findings as inference-based where the
missing context prevents confirmation.
