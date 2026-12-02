"""مولّد تلقائياً — مكتبة pytest_xdist لـ APL.

تشغيل الاختبارات بالتوازي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xdist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_XDIST_FUNCS = {
    "إكس_ديست_بلوجين_بارس_نومبروسيسيس": "xdist.plugin.parse_numprocesses",
    "إكس_ديست_بلوجين_بيتيست_ادهوكس": "xdist.plugin.pytest_addhooks",
    "إكس_ديست_بلوجين_بيتيست_ادوبتيون": "xdist.plugin.pytest_addoption",
    "إكس_ديست_بلوجين_بيتيست_كسديست_اوتو_نوم_وركيرس": "xdist.plugin.pytest_xdist_auto_num_workers",
    "إكس_ديست_بلوجين_بيتيست_كمدلين_مين": "xdist.plugin.pytest_cmdline_main",
    "إكس_ديست_بلوجين_بيتيست_كونفيجور": "xdist.plugin.pytest_configure",
    "إكس_ديست_بلوجين_جلب_كسديست_وركير_يد": "xdist.plugin.get_xdist_worker_id",
    "إكس_ديست_بلوجين_يس_كسديست_كونترولير": "xdist.plugin.is_xdist_controller",
    "إكس_ديست_بلوجين_يس_كسديست_وركير": "xdist.plugin.is_xdist_worker",
    "إكس_ديست_دسيسيون_D_سيسيون": "xdist.dsession.DSession",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_تيرمينال_سوماري": "xdist.dsession.DSession.pytest_terminal_summary",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_رونتيستلوب": "xdist.dsession.DSession.pytest_runtestloop",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_سيسيونستارت": "xdist.dsession.DSession.pytest_sessionstart",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_سيسيونفينيش": "xdist.dsession.DSession.pytest_sessionfinish",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_كسديست_ماك_ستشيدولير": "xdist.dsession.DSession.pytest_xdist_make_scheduler",
    "إكس_ديست_دسيسيون_D_سيسيون_بيتيست_كوليكتيون": "xdist.dsession.DSession.pytest_collection",
    "إكس_ديست_دسيسيون_D_سيسيون_تريجيرشوتدون": "xdist.dsession.DSession.triggershutdown",
    "إكس_ديست_دسيسيون_D_سيسيون_ريبورت_سطر": "xdist.dsession.DSession.report_line",
    "إكس_ديست_دسيسيون_D_سيسيون_لوب_ونك": "xdist.dsession.DSession.loop_once",
    "إكس_ديست_دسيسيون_D_سيسيون_هاندل_كراشيتيم": "xdist.dsession.DSession.handle_crashitem",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_تيستريبورت": "xdist.dsession.DSession.worker_testreport",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_رونتيست_بروتوكول_كومبليت": "xdist.dsession.DSession.worker_runtest_protocol_complete",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_كوليكتريبورت": "xdist.dsession.DSession.worker_collectreport",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_كوليكتيونفينيش": "xdist.dsession.DSession.worker_collectionfinish",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_لوجستارت": "xdist.dsession.DSession.worker_logstart",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_لوجفينيش": "xdist.dsession.DSession.worker_logfinish",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_وارنينج_ريكورديد": "xdist.dsession.DSession.worker_warning_recorded",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_وركيرفينيشيد": "xdist.dsession.DSession.worker_workerfinished",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_وركيريدي": "xdist.dsession.DSession.worker_workerready",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_ونستشيدوليد": "xdist.dsession.DSession.worker_unscheduled",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_يروردون": "xdist.dsession.DSession.worker_errordown",
    "إكس_ديست_دسيسيون_D_سيسيون_وركير_ينتيرنال_خطأ": "xdist.dsession.DSession.worker_internal_error",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير": "xdist.dsession.TerminalDistReporter",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_اكتب_سطر": "xdist.dsession.TerminalDistReporter.write_line",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_تيستنوديدون": "xdist.dsession.TerminalDistReporter.pytest_testnodedown",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_تيستنوديريدي": "xdist.dsession.TerminalDistReporter.pytest_testnodeready",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_كسديست_سيتوبنوديس": "xdist.dsession.TerminalDistReporter.pytest_xdist_setupnodes",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_كسديست_نيوجاتيوي": "xdist.dsession.TerminalDistReporter.pytest_xdist_newgateway",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_جيتستاتوس": "xdist.dsession.TerminalDistReporter.getstatus",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_ريوريت": "xdist.dsession.TerminalDistReporter.rewrite",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_سيتستاتوس": "xdist.dsession.TerminalDistReporter.setstatus",
    "إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_ينسور_شو_ستاتوس": "xdist.dsession.TerminalDistReporter.ensure_show_status",
    "إكس_ديست_دسيسيون_جلب_افتراضي_أقصى_وركير_ريستارت": "xdist.dsession.get_default_max_worker_restart",
    "إكس_ديست_دسيسيون_جلب_وركيرس_ستاتوس_سطر": "xdist.dsession.get_workers_status_line",
    "إكس_ديست_دسيسيون_وركير_ستاتوس": "xdist.dsession.WorkerStatus",
    "إكس_ديست_دسيسيون_ينتيروبتيد": "xdist.dsession.Interrupted",
    "إكس_ديست_ريبورت_ريبورت_كوليكتيون_ديف": "xdist.report.report_collection_diff",
    "إكس_ديست_ريموت_برودوسير": "xdist.remote.Producer",
    "إكس_ديست_ريموت_تيست_كويوي": "xdist.remote.TestQueue",
    "إكس_ديست_ريموت_تيست_كويوي_بوت": "xdist.remote.TestQueue.put",
    "إكس_ديست_ريموت_تيست_كويوي_جلب": "xdist.remote.TestQueue.get",
    "إكس_ديست_ريموت_تيست_كويوي_ريبلاك": "xdist.remote.TestQueue.replace",
    "إكس_ديست_ريموت_تيست_كويوي_قفل": "xdist.remote.TestQueue.lock",
    "إكس_ديست_ريموت_جيتينفوديكت": "xdist.remote.getinfodict",
    "إكس_ديست_ريموت_سيتوب_إعداد": "xdist.remote.setup_config",
    "إكس_ديست_ريموت_سيرياليز_وارنينج_ميساج": "xdist.remote.serialize_warning_message",
    "إكس_ديست_ريموت_ماركير": "xdist.remote.Marker",
    "إكس_ديست_ريموت_وركير_تيتل": "xdist.remote.worker_title",
    "إكس_ديست_ريموت_وركير_معلومات": "xdist.remote.WorkerInfo",
    "إكس_ديست_ريموت_وركير_ينتيراكتور": "xdist.remote.WorkerInteractor",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجريبورت": "xdist.remote.WorkerInteractor.pytest_runtest_logreport",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجستارت": "xdist.remote.WorkerInteractor.pytest_runtest_logstart",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجفينيش": "xdist.remote.WorkerInteractor.pytest_runtest_logfinish",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيستلوب": "xdist.remote.WorkerInteractor.pytest_runtestloop",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_سيسيونستارت": "xdist.remote.WorkerInteractor.pytest_sessionstart",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_سيسيونفينيش": "xdist.remote.WorkerInteractor.pytest_sessionfinish",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتريبورت": "xdist.remote.WorkerInteractor.pytest_collectreport",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون": "xdist.remote.WorkerInteractor.pytest_collection",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون_فينيش": "xdist.remote.WorkerInteractor.pytest_collection_finish",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون_موديفيتيمس": "xdist.remote.WorkerInteractor.pytest_collection_modifyitems",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_وارنينج_ريكورديد": "xdist.remote.WorkerInteractor.pytest_warning_recorded",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_ينتيرناليرور": "xdist.remote.WorkerInteractor.pytest_internalerror",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_ستيل": "xdist.remote.WorkerInteractor.steal",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_سينديفينت": "xdist.remote.WorkerInteractor.sendevent",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_شغّل_واحد_تيست": "xdist.remote.WorkerInteractor.run_one_test",
    "إكس_ديست_ريموت_وركير_ينتيراكتور_هاندل_كوماند": "xdist.remote.WorkerInteractor.handle_command",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج": "xdist.scheduler.protocol.Scheduling",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_أضف_نود": "xdist.scheduler.protocol.Scheduling.add_node",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_أضف_نود_كوليكتيون": "xdist.scheduler.protocol.Scheduling.add_node_collection",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود": "xdist.scheduler.protocol.Scheduling.remove_pending_tests_from_node",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_احذف_نود": "xdist.scheduler.protocol.Scheduling.remove_node",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_ستشيدول": "xdist.scheduler.protocol.Scheduling.schedule",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_مارك_تيست_بيندينج": "xdist.scheduler.protocol.Scheduling.mark_test_pending",
    "إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_مارك_تيست_كومبليت": "xdist.scheduler.protocol.Scheduling.mark_test_complete",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج": "xdist.scheduler.load.LoadScheduling",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_أضف_نود": "xdist.scheduler.load.LoadScheduling.add_node",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_أضف_نود_كوليكتيون": "xdist.scheduler.load.LoadScheduling.add_node_collection",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود": "xdist.scheduler.load.LoadScheduling.remove_pending_tests_from_node",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_احذف_نود": "xdist.scheduler.load.LoadScheduling.remove_node",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_تشيك_ستشيدول": "xdist.scheduler.load.LoadScheduling.check_schedule",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_ستشيدول": "xdist.scheduler.load.LoadScheduling.schedule",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_مارك_تيست_بيندينج": "xdist.scheduler.load.LoadScheduling.mark_test_pending",
    "إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_مارك_تيست_كومبليت": "xdist.scheduler.load.LoadScheduling.mark_test_complete",
    "إكس_ديست_ستشيدولير_لودجراوب_حمّل_جمّع_ستشيدولينج": "xdist.scheduler.loadgroup.LoadGroupScheduling",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج": "xdist.scheduler.loadscope.LoadScopeScheduling",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_أضف_نود": "xdist.scheduler.loadscope.LoadScopeScheduling.add_node",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_أضف_نود_كوليكتيون": "xdist.scheduler.loadscope.LoadScopeScheduling.add_node_collection",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود": "xdist.scheduler.loadscope.LoadScopeScheduling.remove_pending_tests_from_node",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_احذف_نود": "xdist.scheduler.loadscope.LoadScopeScheduling.remove_node",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_ستشيدول": "xdist.scheduler.loadscope.LoadScopeScheduling.schedule",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_مارك_تيست_بيندينج": "xdist.scheduler.loadscope.LoadScopeScheduling.mark_test_pending",
    "إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_مارك_تيست_كومبليت": "xdist.scheduler.loadscope.LoadScopeScheduling.mark_test_complete",
    "إكس_ديست_ستشيدولير_لودفيل_حمّل_ملف_ستشيدولينج": "xdist.scheduler.loadfile.LoadFileScheduling",
    "إكس_ديست_ستشيدولير_وركستيل_نود_بيندينج": "xdist.scheduler.worksteal.NodePending",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج": "xdist.scheduler.worksteal.WorkStealingScheduling",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_أضف_نود": "xdist.scheduler.worksteal.WorkStealingScheduling.add_node",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_أضف_نود_كوليكتيون": "xdist.scheduler.worksteal.WorkStealingScheduling.add_node_collection",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود": "xdist.scheduler.worksteal.WorkStealingScheduling.remove_pending_tests_from_node",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_احذف_نود": "xdist.scheduler.worksteal.WorkStealingScheduling.remove_node",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_تشيك_ستشيدول": "xdist.scheduler.worksteal.WorkStealingScheduling.check_schedule",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_ستشيدول": "xdist.scheduler.worksteal.WorkStealingScheduling.schedule",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_مارك_تيست_بيندينج": "xdist.scheduler.worksteal.WorkStealingScheduling.mark_test_pending",
    "إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_مارك_تيست_كومبليت": "xdist.scheduler.worksteal.WorkStealingScheduling.mark_test_complete",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج": "xdist.scheduler.each.EachScheduling",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_أضف_نود": "xdist.scheduler.each.EachScheduling.add_node",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_أضف_نود_كوليكتيون": "xdist.scheduler.each.EachScheduling.add_node_collection",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود": "xdist.scheduler.each.EachScheduling.remove_pending_tests_from_node",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_احذف_نود": "xdist.scheduler.each.EachScheduling.remove_node",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_ستشيدول": "xdist.scheduler.each.EachScheduling.schedule",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_مارك_تيست_بيندينج": "xdist.scheduler.each.EachScheduling.mark_test_pending",
    "إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_مارك_تيست_كومبليت": "xdist.scheduler.each.EachScheduling.mark_test_complete",
    "إكس_ديست_لوبونفيل_بيتيست_ادوبتيون": "xdist.looponfail.pytest_addoption",
    "إكس_ديست_لوبونفيل_بيتيست_كمدلين_مين": "xdist.looponfail.pytest_cmdline_main",
    "إكس_ديست_لوبونفيل_حالة_ريكوردير": "xdist.looponfail.StatRecorder",
    "إكس_ديست_لوبونفيل_حالة_ريكوردير_تشيك": "xdist.looponfail.StatRecorder.check",
    "إكس_ديست_لوبونفيل_حالة_ريكوردير_ريك": "xdist.looponfail.StatRecorder.rec",
    "إكس_ديست_لوبونفيل_حالة_ريكوردير_فيل": "xdist.looponfail.StatRecorder.fil",
    "إكس_ديست_لوبونفيل_حالة_ريكوردير_ويتونتشانج": "xdist.looponfail.StatRecorder.waitonchange",
    "إكس_ديست_لوبونفيل_ريبر_بيتيست_لوبونفيلينفو": "xdist.looponfail.repr_pytest_looponfailinfo",
    "إكس_ديست_لوبونفيل_ريموت_كونترول": "xdist.looponfail.RemoteControl",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_تراك": "xdist.looponfail.RemoteControl.trace",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_رونسيسيون": "xdist.looponfail.RemoteControl.runsession",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_سيتوب": "xdist.looponfail.RemoteControl.setup",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_لوب_ونك": "xdist.looponfail.RemoteControl.loop_once",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_ينسور_تيردون": "xdist.looponfail.RemoteControl.ensure_teardown",
    "إكس_ديست_لوبونفيل_ريموت_كونترول_ينيتجاتيوي": "xdist.looponfail.RemoteControl.initgateway",
    "إكس_ديست_لوبونفيل_لوبونفيل_مين": "xdist.looponfail.looponfail_main",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون": "xdist.looponfail.WorkerFailSession",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_DEBUG": "xdist.looponfail.WorkerFailSession.DEBUG",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_رونتيست_لوجريبورت": "xdist.looponfail.WorkerFailSession.pytest_runtest_logreport",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_كوليكتريبورت": "xdist.looponfail.WorkerFailSession.pytest_collectreport",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_كوليكتيون": "xdist.looponfail.WorkerFailSession.pytest_collection",
    "إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_مين": "xdist.looponfail.WorkerFailSession.main",
    "إكس_ديست_لوبونفيل_ينيت_وركير_سيسيون": "xdist.looponfail.init_worker_session",
    "إكس_ديست_نيوهوكس_بيتيست_تيستنوديدون": "xdist.newhooks.pytest_testnodedown",
    "إكس_ديست_نيوهوكس_بيتيست_تيستنوديريدي": "xdist.newhooks.pytest_testnodeready",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_اوتو_نوم_وركيرس": "xdist.newhooks.pytest_xdist_auto_num_workers",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_جيتريموتيمودول": "xdist.newhooks.pytest_xdist_getremotemodule",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_رسينكستارت": "xdist.newhooks.pytest_xdist_rsyncstart",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_رسينكفينيش": "xdist.newhooks.pytest_xdist_rsyncfinish",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_سيتوبنوديس": "xdist.newhooks.pytest_xdist_setupnodes",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_ماك_ستشيدولير": "xdist.newhooks.pytest_xdist_make_scheduler",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_نود_كوليكتيون_فينيشيد": "xdist.newhooks.pytest_xdist_node_collection_finished",
    "إكس_ديست_نيوهوكس_بيتيست_كسديست_نيوجاتيوي": "xdist.newhooks.pytest_xdist_newgateway",
    "إكس_ديست_نيوهوكس_بيتيست_كونفيجور_نود": "xdist.newhooks.pytest_configure_node",
    "إكس_ديست_نيوهوكس_بيتيست_هاندليكراشيتيم": "xdist.newhooks.pytest_handlecrashitem",
    "إكس_ديست_وركيرماناج_بارس_تكس_سبيك_إعداد": "xdist.workermanage.parse_tx_spec_config",
    "إكس_ديست_وركيرماناج_ماركير": "xdist.workermanage.Marker",
    "إكس_ديست_وركيرماناج_ماك_ريلتوروت": "xdist.workermanage.make_reltoroot",
    "إكس_ديست_وركيرماناج_نود_ماناجير": "xdist.workermanage.NodeManager",
    "إكس_ديست_وركيرماناج_نود_ماناجير_تيردون_نوديس": "xdist.workermanage.NodeManager.teardown_nodes",
    "إكس_ديست_وركيرماناج_نود_ماناجير_رسينك": "xdist.workermanage.NodeManager.rsync",
    "إكس_ديست_وركيرماناج_نود_ماناجير_رسينك_روتس": "xdist.workermanage.NodeManager.rsync_roots",
    "إكس_ديست_وركيرماناج_نود_ماناجير_سيتوب_نود": "xdist.workermanage.NodeManager.setup_node",
    "إكس_ديست_وركيرماناج_نود_ماناجير_سيتوب_نوديس": "xdist.workermanage.NodeManager.setup_nodes",
    "إكس_ديست_وركيرماناج_هوست_R_تزامن": "xdist.workermanage.HostRSync",
    "إكس_ديست_وركيرماناج_هوست_R_تزامن_أضف_تارجيت_هوست": "xdist.workermanage.HostRSync.add_target_host",
    "إكس_ديست_وركيرماناج_هوست_R_تزامن_صفّي": "xdist.workermanage.HostRSync.filter",
    "إكس_ديست_وركيرماناج_وركير_كونترولير": "xdist.workermanage.WorkerController",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_بروسيس_فروم_ريموت": "xdist.workermanage.WorkerController.process_from_remote",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_سيتوب": "xdist.workermanage.WorkerController.setup",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_رونتيست_سوم": "xdist.workermanage.WorkerController.send_runtest_some",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_رونتيست_كل": "xdist.workermanage.WorkerController.send_runtest_all",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_ستيل": "xdist.workermanage.WorkerController.send_steal",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_سيندكوماند": "xdist.workermanage.WorkerController.sendcommand",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_شوتدون": "xdist.workermanage.WorkerController.shutdown",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_نوتيفي_ينبروك": "xdist.workermanage.WorkerController.notify_inproc",
    "إكس_ديست_وركيرماناج_وركير_كونترولير_ينسور_تيردون": "xdist.workermanage.WorkerController.ensure_teardown",
    "إكس_ديست_وركيرماناج_ونسيرياليز_وارنينج_ميساج": "xdist.workermanage.unserialize_warning_message",
}

PYTEST_XDIST_CONSTS = {
    "إكس_ديست_ستشيدولير_وركستيل_MIN_بيندينج": "xdist.scheduler.worksteal.MIN_PENDING",
    "إكس_ديست_نيوهوكس_TYPE_تشيكينج": "xdist.newhooks.TYPE_CHECKING",
    "إكس_ديست_وركيرماناج_نود_ماناجير_EXIT_مهلة": "xdist.workermanage.NodeManager.EXIT_TIMEOUT",
}

IMPORT_MODULES = ['xdist', 'xdist.dsession', 'xdist.looponfail', 'xdist.newhooks', 'xdist.plugin', 'xdist.remote', 'xdist.report', 'xdist.scheduler.each', 'xdist.scheduler.load', 'xdist.scheduler.loadfile', 'xdist.scheduler.loadgroup', 'xdist.scheduler.loadscope', 'xdist.scheduler.protocol', 'xdist.scheduler.worksteal', 'xdist.workermanage']
IMPORT_CHECK = r"(?<![\w.])(?:xdist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_XDIST_HELP = [
    "# pytest_xdist - تشغيل الاختبارات بالتوازي",
]

_PYTEST_XDIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_xdist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_XDIST_CONSTS:
        return PYTEST_XDIST_CONSTS[word]
    if word in PYTEST_XDIST_FUNCS:
        return PYTEST_XDIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_XDIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_XDIST_TOKEN.sub(_pytest_xdist_replace, text)
