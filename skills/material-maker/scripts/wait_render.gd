extends SceneTree
func _initialize():
    start_later.call_deferred()

func start_later():
    for i in range(24):
        await process_frame
    print("MM_START ", OS.get_cmdline_args(), " ", root.get_child_count())
    var s = load("res://parse_args.tscn")
    if s == null:
        quit(9)
        return
    var scene = s.instantiate()
    root.add_child(scene)
    current_scene = scene
