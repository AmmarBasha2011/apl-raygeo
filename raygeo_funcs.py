"""مولّد تلقائياً — مكتبة raygeo لـ APL.

مكتبة raygeo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية raygeo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAYGEO_FUNCS = {
    "ريجيو_دريفير_اناليزير_بروكسي_بروكسي_سيرفير": "raygeo.driver.analyzer.proxy.ProxyServer",
    "ريجيو_دريفير_اناليزير_بروكسي_بروكسي_سيرفير_إيقاف": "raygeo.driver.analyzer.proxy.ProxyServer.stop",
    "ريجيو_دريفير_اناليزير_بروكسي_شغّل_بروكسي": "raygeo.driver.analyzer.proxy.run_proxy",
    "ريجيو_دريفير_اناليزير_توي_اناليزير_توي": "raygeo.driver.analyzer.tui.AnalyzerTui",
    "ريجيو_دريفير_اناليزير_توي_اناليزير_توي_دراو": "raygeo.driver.analyzer.tui.AnalyzerTui.draw",
    "ريجيو_دريفير_اناليزير_توي_اناليزير_توي_ساف": "raygeo.driver.analyzer.tui.AnalyzerTui.save",
    "ريجيو_دريفير_اناليزير_توي_اناليزير_توي_شغّل": "raygeo.driver.analyzer.tui.AnalyzerTui.run",
    "ريجيو_دريفير_اناليزير_توي_اناليزير_توي_هاندل_مفتاح": "raygeo.driver.analyzer.tui.AnalyzerTui.handle_key",
    "ريجيو_دريفير_اناليزير_توي_شغّل_توي": "raygeo.driver.analyzer.tui.run_tui",
    "ريجيو_دريفير_اناليزير_جولدين_اسيرت_كابتور_مطابقات_جولدين": "raygeo.driver.analyzer.golden.assert_capture_matches_golden",
    "ريجيو_دريفير_اناليزير_ديكود_جربل_ديكودير": "raygeo.driver.analyzer.decode.GrblDecoder",
    "ريجيو_دريفير_اناليزير_ديكود_جربل_ديكودير_ديكود_فرام": "raygeo.driver.analyzer.decode.GrblDecoder.decode_frame",
    "ريجيو_دريفير_اناليزير_ديكود_جلب_ديكودير": "raygeo.driver.analyzer.decode.get_decoder",
    "ريجيو_دريفير_اناليزير_ديكود_ديكودير": "raygeo.driver.analyzer.decode.Decoder",
    "ريجيو_دريفير_اناليزير_ديكود_ديكودير_ديكود_فرام": "raygeo.driver.analyzer.decode.Decoder.decode_frame",
    "ريجيو_دريفير_اناليزير_ديكود_ديكودير_ريسيت": "raygeo.driver.analyzer.decode.Decoder.reset",
    "ريجيو_دريفير_اناليزير_ديكود_ديكودير_ناميس": "raygeo.driver.analyzer.decode.decoder_names",
    "ريجيو_دريفير_اناليزير_ديكود_راو_ديكودير": "raygeo.driver.analyzer.decode.RawDecoder",
    "ريجيو_دريفير_اناليزير_ديكود_رويدا_ديكودير": "raygeo.driver.analyzer.decode.RuidaDecoder",
    "ريجيو_دريفير_اناليزير_ديكود_رويدا_ديكودير_ديكود_فرام": "raygeo.driver.analyzer.decode.RuidaDecoder.decode_frame",
    "ريجيو_دريفير_اناليزير_ديكود_رويدا_ديكودير_ريسيت": "raygeo.driver.analyzer.decode.RuidaDecoder.reset",
    "ريجيو_دريفير_اناليزير_ديكود_ريجيستير_ديكودير": "raygeo.driver.analyzer.decode.register_decoder",
    "ريجيو_دريفير_اناليزير_ديكود_ريندير_ليستينج": "raygeo.driver.analyzer.decode.render_listing",
    "ريجيو_دريفير_اناليزير_ديكود_فورمات_فرام": "raygeo.driver.analyzer.decode.format_frame",
    "ريجيو_دريفير_اناليزير_ديكود_هيكس_ديكودير": "raygeo.driver.analyzer.decode.HexDecoder",
    "ريجيو_دريفير_اناليزير_ديكود_هيكس_ديكودير_ديكود_فرام": "raygeo.driver.analyzer.decode.HexDecoder.decode_frame",
    "ريجيو_دريفير_اناليزير_ريبلي_ريبلي_فراميس": "raygeo.driver.analyzer.replay.replay_frames",
    "ريجيو_دريفير_اناليزير_ريبلي_ريبلي_كابتور": "raygeo.driver.analyzer.replay.replay_capture",
    "ريجيو_دريفير_اناليزير_كابتور_ريكوردير": "raygeo.driver.analyzer.capture.Recorder",
    "ريجيو_دريفير_اناليزير_كابتور_فرام": "raygeo.driver.analyzer.capture.Frame",
    "ريجيو_دريفير_اناليزير_كابتور_فرام_إلى_جسون": "raygeo.driver.analyzer.capture.Frame.to_json",
    "ريجيو_دريفير_اناليزير_كابتور_فرام_بيلود": "raygeo.driver.analyzer.capture.Frame.payload",
    "ريجيو_دريفير_اناليزير_كابتور_فرام_فروم_جسون": "raygeo.driver.analyzer.capture.Frame.from_json",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور": "raygeo.driver.analyzer.capture.Capture",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور_ألحق": "raygeo.driver.analyzer.capture.Capture.append",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور_ألحق_نوت": "raygeo.driver.analyzer.capture.Capture.append_note",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور_حمّل": "raygeo.driver.analyzer.capture.Capture.load",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور_ساف": "raygeo.driver.analyzer.capture.Capture.save",
    "ريجيو_دريفير_اناليزير_ليستينير_سيرف": "raygeo.driver.analyzer.listener.serve",
    "ريجيو_دريفير_اناليزير_ليستينير_كونيكت_اوثينتيكاتيد": "raygeo.driver.analyzer.listener.connect_authenticated",
    "ريجيو_دريفير_اناليزير_ليستينير_ماك_سيرفير_سل_كونتيكست": "raygeo.driver.analyzer.listener.make_server_ssl_context",
    "ريجيو_دريفير_اناليزير_ليستينير_ماك_كلينت_سل_كونتيكست": "raygeo.driver.analyzer.listener.make_client_ssl_context",
    "ريجيو_دريفير_اناليزير_ليستينير_هل_لوباك": "raygeo.driver.analyzer.listener.is_loopback",
    "ريجيو_دريفير_باثس_إعداد_دير": "raygeo.driver.paths.config_dir",
    "ريجيو_دريفير_باثس_افتراضي_إعداد_مسار": "raygeo.driver.paths.default_config_path",
    "ريجيو_دريفير_جربل_يمولاتور_جربل_يمولاتور": "raygeo.driver.grbl.emulator.GrblEmulator",
    "ريجيو_دريفير_جربل_يمولاتور_جربل_يمولاتور_شغّل": "raygeo.driver.grbl.emulator.GrblEmulator.run",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور": "raygeo.driver.ruida.emulator.RuidaEmulator",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_إيقاف": "raygeo.driver.ruida.emulator.RuidaEmulator.stop",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_بدء": "raygeo.driver.ruida.emulator.RuidaEmulator.start",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_ضبط_باوسيد": "raygeo.driver.ruida.emulator.RuidaEmulator.set_paused",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_ضبط_بوسيتيون": "raygeo.driver.ruida.emulator.RuidaEmulator.set_position",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_ضبط_جوب_رونينج": "raygeo.driver.ruida.emulator.RuidaEmulator.set_job_running",
    "ريجيو_دريفير_رويدا_يمولاتور_رويدا_يمولاتور_ضبط_موفينج": "raygeo.driver.ruida.emulator.RuidaEmulator.set_moving",
    "ريجيو_دريفير_رويدا_يمولاتور_سويزل_بيت": "raygeo.driver.ruida.emulator.swizzle_byte",
    "ريجيو_دريفير_رويدا_يمولاتور_صحيح_35": "raygeo.driver.ruida.emulator.int35",
    "ريجيو_دريفير_رويدا_يمولاتور_ونسويزل_بيت": "raygeo.driver.ruida.emulator.unswizzle_byte",
    "ريجيو_دريفير_رويدا_يمولاتور_وينت_35": "raygeo.driver.ruida.emulator.uint35",
    "ريجيو_دريفير_ريجس_بتي_سيريال_بتي_سيريال_ديفيك": "raygeo.driver.rigs.pty_serial.PtySerialDevice",
    "ريجيو_دريفير_ريجس_بتي_سيريال_بتي_سيريال_ديفيك_أغلق": "raygeo.driver.rigs.pty_serial.PtySerialDevice.close",
    "ريجيو_دريفير_ريجس_بتي_سيريال_بتي_سيريال_ديفيك_اكتب": "raygeo.driver.rigs.pty_serial.PtySerialDevice.write",
    "ريجيو_دريفير_ريجس_ودب_ودب_ديفيك": "raygeo.driver.rigs.udp.UdpDevice",
    "ريجيو_دريفير_ريجس_ودب_ودب_ديفيك_إيقاف": "raygeo.driver.rigs.udp.UdpDevice.stop",
    "ريجيو_دريفير_ريجس_ودب_ودب_ديفيك_بدء": "raygeo.driver.rigs.udp.UdpDevice.start",
    "ريجيو_دريفير_ريجس_ودب_ودب_ديفيك_سيند_إلى": "raygeo.driver.rigs.udp.UdpDevice.send_to",
    "ريجيو_دريفير_سموثي_يمولاتور_سموثي_يمولاتور": "raygeo.driver.smoothie.emulator.SmoothieEmulator",
    "ريجيو_دريفير_سموثي_يمولاتور_سموثي_يمولاتور_شغّل": "raygeo.driver.smoothie.emulator.SmoothieEmulator.run",
    "ريجيو_دريفير_سيرفيك_ستاتوس": "raygeo.driver.service.status",
    "ريجيو_دريفير_سيرفيك_سيرفيك_خطأ": "raygeo.driver.service.ServiceError",
    "ريجيو_دريفير_سيرفيك_سيستيمد_ونيت": "raygeo.driver.service.systemd_unit",
    "ريجيو_دريفير_سيرفيك_لاونتشد_بليست": "raygeo.driver.service.launchd_plist",
    "ريجيو_دريفير_سيرفيك_نوافذ_تاسك_كوماند": "raygeo.driver.service.windows_task_command",
    "ريجيو_دريفير_سيرفيك_ونينستال": "raygeo.driver.service.uninstall",
    "ريجيو_دريفير_سيرفيك_ينستال": "raygeo.driver.service.install",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_كستول_يمولاتور": "raygeo.driver.xtool_d1.emulator.XtoolEmulator",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_كستول_يمولاتور_إيقاف": "raygeo.driver.xtool_d1.emulator.XtoolEmulator.stop",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_كستول_يمولاتور_بدء": "raygeo.driver.xtool_d1.emulator.XtoolEmulator.start",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_كستول_يمولاتور_برودكاست": "raygeo.driver.xtool_d1.emulator.XtoolEmulator.broadcast",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_كستول_يمولاتور_تريجير_خطأ": "raygeo.driver.xtool_d1.emulator.XtoolEmulator.trigger_error",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_M_2_يمولاتور": "raygeo.driver.xtool_m2.emulator.M2Emulator",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_M_2_يمولاتور_أغلق": "raygeo.driver.xtool_m2.emulator.M2Emulator.close",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_M_2_يمولاتور_بدء": "raygeo.driver.xtool_m2.emulator.M2Emulator.start",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_ديكود_بروتوكول_فرام": "raygeo.driver.xtool_m2.emulator.decode_protocol_frame",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_كرك_16": "raygeo.driver.xtool_m2.emulator.crc16",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_ينكود_بروتوكول_فرام": "raygeo.driver.xtool_m2.emulator.encode_protocol_frame",
    "ريجيو_دريفير_كلي_اناليزير_أضف_اناليزير_بارسير": "raygeo.driver.cli.analyzer.add_analyzer_parser",
    "ريجيو_دريفير_كلي_اناليزير_أضف_بروتوكول_ارجومينتس": "raygeo.driver.cli.analyzer.add_protocol_arguments",
    "ريجيو_دريفير_كلي_اناليزير_افتح_ساورك_سيسيون": "raygeo.driver.cli.analyzer.open_source_session",
    "ريجيو_دريفير_كلي_اناليزير_كمد_بروكسي": "raygeo.driver.cli.analyzer.cmd_proxy",
    "ريجيو_دريفير_كلي_اناليزير_كمد_توي": "raygeo.driver.cli.analyzer.cmd_tui",
    "ريجيو_دريفير_كلي_اناليزير_كمد_ديكود": "raygeo.driver.cli.analyzer.cmd_decode",
    "ريجيو_دريفير_كلي_اناليزير_كمد_ريبلي": "raygeo.driver.cli.analyzer.cmd_replay",
    "ريجيو_دريفير_كلي_اناليزير_كمد_ريكورد": "raygeo.driver.cli.analyzer.cmd_record",
    "ريجيو_دريفير_كلي_دايمون_أضف_دايمون_بارسير": "raygeo.driver.cli.daemon.add_daemon_parser",
    "ريجيو_دريفير_كلي_دايمون_أضف_ديفيك": "raygeo.driver.cli.daemon.add_device",
    "ريجيو_دريفير_كلي_دايمون_إعداد_فروم_قاموس": "raygeo.driver.cli.daemon.config_from_dict",
    "ريجيو_دريفير_كلي_دايمون_احذف_ديفيك": "raygeo.driver.cli.daemon.remove_device",
    "ريجيو_دريفير_كلي_دايمون_اكتب_سيتوب_إعداد": "raygeo.driver.cli.daemon.write_setup_config",
    "ريجيو_دريفير_كلي_دايمون_حمّل_إعداد": "raygeo.driver.cli.daemon.load_config",
    "ريجيو_دريفير_كلي_دايمون_كمد_دايمون": "raygeo.driver.cli.daemon.cmd_daemon",
    "ريجيو_دريفير_كلي_ديبوج_أضف_ديبوج_بارسير": "raygeo.driver.cli.debug.add_debug_parser",
    "ريجيو_دريفير_كلي_ديبوج_كمد_ديسكوفير": "raygeo.driver.cli.debug.cmd_discover",
    "ريجيو_دريفير_كلي_ديبوج_كمد_سكان": "raygeo.driver.cli.debug.cmd_scan",
    "ريجيو_دريفير_كلي_ديبوج_كمد_قائمة": "raygeo.driver.cli.debug.cmd_list",
    "ريجيو_دريفير_كلي_ديبوج_كمد_كونيكتيون": "raygeo.driver.cli.debug.cmd_connection",
    "ريجيو_دريفير_كلي_ديبوج_كمد_معلومات": "raygeo.driver.cli.debug.cmd_info",
    "ريجيو_دريفير_كلي_مين_امين": "raygeo.driver.cli.main.amain",
    "ريجيو_دريفير_كلي_مين_بويلد_بارسير": "raygeo.driver.cli.main.build_parser",
    "ريجيو_دريفير_كلي_مين_شغّل_عرض": "raygeo.driver.cli.main.RunView",
    "ريجيو_دريفير_كلي_مين_شغّل_عرض_بروجريس": "raygeo.driver.cli.main.RunView.progress",
    "ريجيو_دريفير_كلي_مين_شغّل_عرض_ريندير": "raygeo.driver.cli.main.RunView.render",
    "ريجيو_دريفير_كلي_مين_شغّل_عرض_عند_حالة": "raygeo.driver.cli.main.RunView.on_state",
    "ريجيو_دريفير_كلي_مين_شغّل_عرض_فينيش": "raygeo.driver.cli.main.RunView.finish",
    "ريجيو_دريفير_كلي_مين_كمد_ستاتوس": "raygeo.driver.cli.main.cmd_status",
    "ريجيو_دريفير_كلي_مين_كمد_شغّل": "raygeo.driver.cli.main.cmd_run",
    "ريجيو_دريفير_كلي_مين_مين": "raygeo.driver.cli.main.main",
    "ريجيو_دريفير_مارلين_يمولاتور_مارلين_يمولاتور": "raygeo.driver.marlin.emulator.MarlinEmulator",
    "ريجيو_دريفير_مارلين_يمولاتور_مارلين_يمولاتور_شغّل": "raygeo.driver.marlin.emulator.MarlinEmulator.run",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور": "raygeo.driver.octoprint.emulator.OctoPrintEmulator",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_إيقاف": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.stop",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_بدء": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.start",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_بدء_برينت": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.start_print",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_سيند_فرام": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.send_frame",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_ضبط_حالة_نص": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.set_state_text",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_وكتو_برينت_يمولاتور_فينيش_برينت": "raygeo.driver.octoprint.emulator.OctoPrintEmulator.finish_print",
    "ريجيو_دريفير_يرورس_ينسيكور_ليستينير_خطأ": "raygeo.driver.errors.InsecureListenerError",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_يسب_3_د_يمولاتور": "raygeo.driver.esp3d.emulator.Esp3dEmulator",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_يسب_3_د_يمولاتور_إيقاف": "raygeo.driver.esp3d.emulator.Esp3dEmulator.stop",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_يسب_3_د_يمولاتور_بدء": "raygeo.driver.esp3d.emulator.Esp3dEmulator.start",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_يسب_3_د_يمولاتور_برودكاست": "raygeo.driver.esp3d.emulator.Esp3dEmulator.broadcast",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_يسب_3_د_يمولاتور_ضبط_ستاتوس": "raygeo.driver.esp3d.emulator.Esp3dEmulator.set_status",
    "ريجيو_ريجيو_ينيت_تسجيل": "raygeo.raygeo.init_logging",
    "ريجيو_كلي_سيناريوس_بويلد_سيناريو": "raygeo.cli.scenarios.build_scenario",
    "ريجيو_كلي_سيناريوس_ريجيستير_سيناريو": "raygeo.cli.scenarios.register_scenario",
    "ريجيو_كلي_سيناريوس_ريكت": "raygeo.cli.scenarios.rect",
    "ريجيو_كلي_سيناريوس_سيركل_بوليجون": "raygeo.cli.scenarios.circle_polygon",
    "ريجيو_كلي_سيناريوس_سيناريو": "raygeo.cli.scenarios.Scenario",
    "ريجيو_كلي_سيناريوس_سيناريو_فروم_سفج": "raygeo.cli.scenarios.scenario_from_svg",
    "ريجيو_كلي_سيناريوس_شغّل_ينتري": "raygeo.cli.scenarios.run_entry",
    "ريجيو_كلي_كليريد_ريبويلد_كليريد": "raygeo.cli.cleared.rebuild_cleared",
    "ريجيو_كلي_كوماندس_بروفيل_كليريد_اري_كمد_ريجيستير": "raygeo.cli.commands.profile_cleared_area_cmd.register",
    "ريجيو_كلي_كوماندس_بروفيل_كليريد_اري_كمد_شغّل": "raygeo.cli.commands.profile_cleared_area_cmd.run",
    "ريجيو_كلي_كوماندس_بروفيل_كمد_ريجيستير": "raygeo.cli.commands.profile_cmd.register",
    "ريجيو_كلي_كوماندس_بروفيل_كمد_شغّل": "raygeo.cli.commands.profile_cmd.run",
    "ريجيو_كلي_كوماندس_بروفيل_وافيفرونت_كمد_ريجيستير": "raygeo.cli.commands.profile_wavefront_cmd.register",
    "ريجيو_كلي_كوماندس_بروفيل_وافيفرونت_كمد_شغّل": "raygeo.cli.commands.profile_wavefront_cmd.run",
    "ريجيو_كلي_كوماندس_برينت_كمد_ريجيستير": "raygeo.cli.commands.print_cmd.register",
    "ريجيو_كلي_كوماندس_برينت_كمد_شغّل": "raygeo.cli.commands.print_cmd.run",
    "ريجيو_كلي_كوماندس_تراك_كمد_ريجيستير": "raygeo.cli.commands.trace_cmd.register",
    "ريجيو_كلي_كوماندس_تراك_كمد_شغّل": "raygeo.cli.commands.trace_cmd.run",
    "ريجيو_كلي_كوماندس_ينسبيكت_كمد_ريجيستير": "raygeo.cli.commands.inspect_cmd.register",
    "ريجيو_كلي_كوماندس_ينسبيكت_كمد_شغّل": "raygeo.cli.commands.inspect_cmd.run",
    "ريجيو_كلي_مين_مين": "raygeo.cli.main.main",
    "ريجيو_كلي_ينسبيكتور_باتش_ويدجيت_يفينتس": "raygeo.cli.inspector.patch_widget_events",
    "ريجيو_كلي_ينسبيكتور_ينسبيكتور": "raygeo.cli.inspector.Inspector",
    "ريجيو_ينومس_كوت_سيد": "raygeo.enums.CutSide",
    "ريجيو_ينومس_كوت_وردير": "raygeo.enums.CutOrder",
}

RAYGEO_CONSTS = {
    "ريجيو_دريفير_اناليزير_بروكسي_RX": "raygeo.driver.analyzer.proxy.RX",
    "ريجيو_دريفير_اناليزير_بروكسي_TX": "raygeo.driver.analyzer.proxy.TX",
    "ريجيو_دريفير_اناليزير_بروكسي_فرامينج_LINES": "raygeo.driver.analyzer.proxy.FRAMING_LINES",
    "ريجيو_دريفير_اناليزير_بروكسي_فرامينج_RAW": "raygeo.driver.analyzer.proxy.FRAMING_RAW",
    "ريجيو_دريفير_اناليزير_توي_RX": "raygeo.driver.analyzer.tui.RX",
    "ريجيو_دريفير_اناليزير_توي_TX": "raygeo.driver.analyzer.tui.TX",
    "ريجيو_دريفير_اناليزير_جولدين_REGEN": "raygeo.driver.analyzer.golden.REGEN",
    "ريجيو_دريفير_اناليزير_ديكود_RX": "raygeo.driver.analyzer.decode.RX",
    "ريجيو_دريفير_اناليزير_ديكود_TX": "raygeo.driver.analyzer.decode.TX",
    "ريجيو_دريفير_اناليزير_ريبلي_TX": "raygeo.driver.analyzer.replay.TX",
    "ريجيو_دريفير_اناليزير_كابتور_RX": "raygeo.driver.analyzer.capture.RX",
    "ريجيو_دريفير_اناليزير_كابتور_TX": "raygeo.driver.analyzer.capture.TX",
    "ريجيو_دريفير_اناليزير_كابتور_كابتور_فورمات_فيرسيون": "raygeo.driver.analyzer.capture.CAPTURE_FORMAT_VERSION",
    "ريجيو_دريفير_اناليزير_ليستينير_TOKEN_تشالينج": "raygeo.driver.analyzer.listener.TOKEN_CHALLENGE",
    "ريجيو_دريفير_اناليزير_ليستينير_TOKEN_ريجيكتيد": "raygeo.driver.analyzer.listener.TOKEN_REJECTED",
    "ريجيو_دريفير_باثس_APP_NAME": "raygeo.driver.paths.APP_NAME",
    "ريجيو_دريفير_جربل_يمولاتور_ALARM_LOCK_MSG": "raygeo.driver.grbl.emulator.ALARM_LOCK_MSG",
    "ريجيو_دريفير_جربل_يمولاتور_GRBL_فيرسيون": "raygeo.driver.grbl.emulator.GRBL_VERSION",
    "ريجيو_دريفير_جربل_يمولاتور_LINE_بوفير_SIZE": "raygeo.driver.grbl.emulator.LINE_BUFFER_SIZE",
    "ريجيو_دريفير_جربل_يمولاتور_RX_بوفير_SIZE": "raygeo.driver.grbl.emulator.RX_BUFFER_SIZE",
    "ريجيو_دريفير_جربل_يمولاتور_بلانير_بلوكس": "raygeo.driver.grbl.emulator.PLANNER_BLOCKS",
    "ريجيو_دريفير_جربل_يمولاتور_جربل_يمولاتور_TICK": "raygeo.driver.grbl.emulator.GrblEmulator.TICK",
    "ريجيو_دريفير_جربل_يمولاتور_ويلكوم": "raygeo.driver.grbl.emulator.WELCOME",
    "ريجيو_دريفير_رويدا_يمولاتور_ACK": "raygeo.driver.ruida.emulator.ACK",
    "ريجيو_دريفير_رويدا_يمولاتور_CARD_ID_ادريس": "raygeo.driver.ruida.emulator.CARD_ID_ADDRESS",
    "ريجيو_دريفير_رويدا_يمولاتور_ستاتوس_باوسيد": "raygeo.driver.ruida.emulator.STATUS_PAUSED",
    "ريجيو_دريفير_رويدا_يمولاتور_ستاتوس_رونينج": "raygeo.driver.ruida.emulator.STATUS_RUNNING",
    "ريجيو_دريفير_رويدا_يمولاتور_ستاتوس_موفينج": "raygeo.driver.ruida.emulator.STATUS_MOVING",
    "ريجيو_دريفير_رويدا_يمولاتور_ماتشين_ستاتوس_ادريس": "raygeo.driver.ruida.emulator.MACHINE_STATUS_ADDRESS",
    "ريجيو_دريفير_رويدا_يمولاتور_ماتشين_فيتوريس_ادريس": "raygeo.driver.ruida.emulator.MACHINE_FEATURES_ADDRESS",
    "ريجيو_دريفير_رويدا_يمولاتور_مينبورد_فيرسيون_ادريس": "raygeo.driver.ruida.emulator.MAINBOARD_VERSION_ADDRESS",
    "ريجيو_دريفير_سموثي_يمولاتور_TICK": "raygeo.driver.smoothie.emulator.TICK",
    "ريجيو_دريفير_سيرفيك_سيرفيك_NAME": "raygeo.driver.service.SERVICE_NAME",
    "ريجيو_دريفير_سيرفيك_لاونتشد_LABEL": "raygeo.driver.service.LAUNCHD_LABEL",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_JOB_دوراتيون_S": "raygeo.driver.xtool_d1.emulator.JOB_DURATION_S",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_LASER_POWER": "raygeo.driver.xtool_d1.emulator.LASER_POWER",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_WS_GUID": "raygeo.driver.xtool_d1.emulator.WS_GUID",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_افتراضي_SPEED_عامل": "raygeo.driver.xtool_d1.emulator.DEFAULT_SPEED_FACTOR",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_ماتشين_TYPE": "raygeo.driver.xtool_d1.emulator.MACHINE_TYPE",
    "ريجيو_دريفير_كستول_د_1_يمولاتور_هومينج_دوراتيون_S": "raygeo.driver.xtool_d1.emulator.HOMING_DURATION_S",
    "ريجيو_دريفير_كستول_م_2_يمولاتور_GUID": "raygeo.driver.xtool_m2.emulator.GUID",
    "ريجيو_دريفير_كلي_اناليزير_فرامينج_LINES": "raygeo.driver.cli.analyzer.FRAMING_LINES",
    "ريجيو_دريفير_كلي_اناليزير_فرامينج_RAW": "raygeo.driver.cli.analyzer.FRAMING_RAW",
    "ريجيو_دريفير_كلي_دايمون_وبينسل_HINT": "raygeo.driver.cli.daemon.OPENSSL_HINT",
    "ريجيو_دريفير_مارلين_يمولاتور_TICK": "raygeo.driver.marlin.emulator.TICK",
    "ريجيو_دريفير_وكتوبرينت_يمولاتور_TICK": "raygeo.driver.octoprint.emulator.TICK",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_WS_GUID": "raygeo.driver.esp3d.emulator.WS_GUID",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_ستاتوس_IDLE": "raygeo.driver.esp3d.emulator.STATUS_IDLE",
    "ريجيو_دريفير_يسب_3_د_يمولاتور_ستاتوس_RUN": "raygeo.driver.esp3d.emulator.STATUS_RUN",
    "ريجيو_ينومس_كوت_سيد_اوتسيد": "raygeo.enums.CutSide.OUTSIDE",
    "ريجيو_ينومس_كوت_سيد_سينتيرلين": "raygeo.enums.CutSide.CENTERLINE",
    "ريجيو_ينومس_كوت_سيد_ينسيد": "raygeo.enums.CutSide.INSIDE",
    "ريجيو_ينومس_كوت_وردير_اوتسيد_ينسيد": "raygeo.enums.CutOrder.OUTSIDE_INSIDE",
    "ريجيو_ينومس_كوت_وردير_ينسيد_اوتسيد": "raygeo.enums.CutOrder.INSIDE_OUTSIDE",
}

IMPORT_MODULES = ['image', 'raygeo', 'raygeo.cli.cleared', 'raygeo.cli.commands.inspect_cmd', 'raygeo.cli.commands.print_cmd', 'raygeo.cli.commands.profile_cleared_area_cmd', 'raygeo.cli.commands.profile_cmd', 'raygeo.cli.commands.profile_wavefront_cmd', 'raygeo.cli.commands.trace_cmd', 'raygeo.cli.inspector', 'raygeo.cli.main', 'raygeo.cli.scenarios', 'raygeo.driver.analyzer.capture', 'raygeo.driver.analyzer.decode', 'raygeo.driver.analyzer.golden', 'raygeo.driver.analyzer.listener', 'raygeo.driver.analyzer.proxy', 'raygeo.driver.analyzer.replay', 'raygeo.driver.analyzer.tui', 'raygeo.driver.cli.analyzer', 'raygeo.driver.cli.daemon', 'raygeo.driver.cli.debug', 'raygeo.driver.cli.main', 'raygeo.driver.errors', 'raygeo.driver.esp3d.emulator', 'raygeo.driver.grbl.emulator', 'raygeo.driver.marlin.emulator', 'raygeo.driver.octoprint.emulator', 'raygeo.driver.paths', 'raygeo.driver.rigs.pty_serial', 'raygeo.driver.rigs.udp', 'raygeo.driver.ruida.emulator', 'raygeo.driver.service', 'raygeo.driver.smoothie.emulator', 'raygeo.driver.xtool_d1.emulator', 'raygeo.driver.xtool_m2.emulator', 'raygeo.enums', 'raygeo.raygeo']
IMPORT_CHECK = r"(?<![\w.])(?:raygeo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAYGEO_HELP = [
    "# raygeo - مكتبة raygeo للغة APL",
]

_RAYGEO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _raygeo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAYGEO_CONSTS:
        return RAYGEO_CONSTS[word]
    if word in RAYGEO_FUNCS:
        return RAYGEO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAYGEO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAYGEO_TOKEN.sub(_raygeo_replace, text)
