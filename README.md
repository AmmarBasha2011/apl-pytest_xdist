# مكتبة pytest_xdist للغة APL

تشغيل الاختبارات بالتوازي. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xdist`.

## التثبيت

```
عمار مكتبة تحميل pytest_xdist
```

أو من داخل مشروعك:

```apl
استورد xdist
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xdist`، فلازم تكون متسطبة:

```
pip install pytest-xdist
```

## الكلمات اللي بتضيفها

**182 عنصراً عربياً** (الدوال: 179، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إكس_ديست_بلوجين_بارس_نومبروسيسيس` | `xdist.plugin.parse_numprocesses` | دالة |
| `إكس_ديست_بلوجين_بيتيست_ادهوكس` | `xdist.plugin.pytest_addhooks` | دالة |
| `إكس_ديست_بلوجين_بيتيست_ادوبتيون` | `xdist.plugin.pytest_addoption` | دالة |
| `إكس_ديست_بلوجين_بيتيست_كسديست_اوتو_نوم_وركيرس` | `xdist.plugin.pytest_xdist_auto_num_workers` | دالة |
| `إكس_ديست_بلوجين_بيتيست_كمدلين_مين` | `xdist.plugin.pytest_cmdline_main` | دالة |
| `إكس_ديست_بلوجين_بيتيست_كونفيجور` | `xdist.plugin.pytest_configure` | دالة |
| `إكس_ديست_بلوجين_جلب_كسديست_وركير_يد` | `xdist.plugin.get_xdist_worker_id` | دالة |
| `إكس_ديست_بلوجين_يس_كسديست_كونترولير` | `xdist.plugin.is_xdist_controller` | دالة |
| `إكس_ديست_بلوجين_يس_كسديست_وركير` | `xdist.plugin.is_xdist_worker` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون` | `xdist.dsession.DSession` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_تيرمينال_سوماري` | `xdist.dsession.DSession.pytest_terminal_summary` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_رونتيستلوب` | `xdist.dsession.DSession.pytest_runtestloop` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_سيسيونستارت` | `xdist.dsession.DSession.pytest_sessionstart` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_سيسيونفينيش` | `xdist.dsession.DSession.pytest_sessionfinish` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_كسديست_ماك_ستشيدولير` | `xdist.dsession.DSession.pytest_xdist_make_scheduler` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_بيتيست_كوليكتيون` | `xdist.dsession.DSession.pytest_collection` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_تريجيرشوتدون` | `xdist.dsession.DSession.triggershutdown` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_ريبورت_سطر` | `xdist.dsession.DSession.report_line` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_لوب_ونك` | `xdist.dsession.DSession.loop_once` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_هاندل_كراشيتيم` | `xdist.dsession.DSession.handle_crashitem` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_تيستريبورت` | `xdist.dsession.DSession.worker_testreport` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_رونتيست_بروتوكول_كومبليت` | `xdist.dsession.DSession.worker_runtest_protocol_complete` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_كوليكتريبورت` | `xdist.dsession.DSession.worker_collectreport` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_كوليكتيونفينيش` | `xdist.dsession.DSession.worker_collectionfinish` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_لوجستارت` | `xdist.dsession.DSession.worker_logstart` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_لوجفينيش` | `xdist.dsession.DSession.worker_logfinish` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_وارنينج_ريكورديد` | `xdist.dsession.DSession.worker_warning_recorded` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_وركيرفينيشيد` | `xdist.dsession.DSession.worker_workerfinished` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_وركيريدي` | `xdist.dsession.DSession.worker_workerready` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_ونستشيدوليد` | `xdist.dsession.DSession.worker_unscheduled` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_يروردون` | `xdist.dsession.DSession.worker_errordown` | دالة |
| `إكس_ديست_دسيسيون_D_سيسيون_وركير_ينتيرنال_خطأ` | `xdist.dsession.DSession.worker_internal_error` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير` | `xdist.dsession.TerminalDistReporter` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_اكتب_سطر` | `xdist.dsession.TerminalDistReporter.write_line` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_تيستنوديدون` | `xdist.dsession.TerminalDistReporter.pytest_testnodedown` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_تيستنوديريدي` | `xdist.dsession.TerminalDistReporter.pytest_testnodeready` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_كسديست_سيتوبنوديس` | `xdist.dsession.TerminalDistReporter.pytest_xdist_setupnodes` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_بيتيست_كسديست_نيوجاتيوي` | `xdist.dsession.TerminalDistReporter.pytest_xdist_newgateway` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_جيتستاتوس` | `xdist.dsession.TerminalDistReporter.getstatus` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_ريوريت` | `xdist.dsession.TerminalDistReporter.rewrite` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_سيتستاتوس` | `xdist.dsession.TerminalDistReporter.setstatus` | دالة |
| `إكس_ديست_دسيسيون_تيرمينال_ديست_ريبورتير_ينسور_شو_ستاتوس` | `xdist.dsession.TerminalDistReporter.ensure_show_status` | دالة |
| `إكس_ديست_دسيسيون_جلب_افتراضي_أقصى_وركير_ريستارت` | `xdist.dsession.get_default_max_worker_restart` | دالة |
| `إكس_ديست_دسيسيون_جلب_وركيرس_ستاتوس_سطر` | `xdist.dsession.get_workers_status_line` | دالة |
| `إكس_ديست_دسيسيون_وركير_ستاتوس` | `xdist.dsession.WorkerStatus` | دالة |
| `إكس_ديست_دسيسيون_ينتيروبتيد` | `xdist.dsession.Interrupted` | دالة |
| `إكس_ديست_ريبورت_ريبورت_كوليكتيون_ديف` | `xdist.report.report_collection_diff` | دالة |
| `إكس_ديست_ريموت_برودوسير` | `xdist.remote.Producer` | دالة |
| `إكس_ديست_ريموت_تيست_كويوي` | `xdist.remote.TestQueue` | دالة |
| `إكس_ديست_ريموت_تيست_كويوي_بوت` | `xdist.remote.TestQueue.put` | دالة |
| `إكس_ديست_ريموت_تيست_كويوي_جلب` | `xdist.remote.TestQueue.get` | دالة |
| `إكس_ديست_ريموت_تيست_كويوي_ريبلاك` | `xdist.remote.TestQueue.replace` | دالة |
| `إكس_ديست_ريموت_تيست_كويوي_قفل` | `xdist.remote.TestQueue.lock` | دالة |
| `إكس_ديست_ريموت_جيتينفوديكت` | `xdist.remote.getinfodict` | دالة |
| `إكس_ديست_ريموت_سيتوب_إعداد` | `xdist.remote.setup_config` | دالة |
| `إكس_ديست_ريموت_سيرياليز_وارنينج_ميساج` | `xdist.remote.serialize_warning_message` | دالة |
| `إكس_ديست_ريموت_ماركير` | `xdist.remote.Marker` | دالة |
| `إكس_ديست_ريموت_وركير_تيتل` | `xdist.remote.worker_title` | دالة |
| `إكس_ديست_ريموت_وركير_معلومات` | `xdist.remote.WorkerInfo` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور` | `xdist.remote.WorkerInteractor` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجريبورت` | `xdist.remote.WorkerInteractor.pytest_runtest_logreport` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجستارت` | `xdist.remote.WorkerInteractor.pytest_runtest_logstart` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيست_لوجفينيش` | `xdist.remote.WorkerInteractor.pytest_runtest_logfinish` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_رونتيستلوب` | `xdist.remote.WorkerInteractor.pytest_runtestloop` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_سيسيونستارت` | `xdist.remote.WorkerInteractor.pytest_sessionstart` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_سيسيونفينيش` | `xdist.remote.WorkerInteractor.pytest_sessionfinish` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتريبورت` | `xdist.remote.WorkerInteractor.pytest_collectreport` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون` | `xdist.remote.WorkerInteractor.pytest_collection` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون_فينيش` | `xdist.remote.WorkerInteractor.pytest_collection_finish` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_كوليكتيون_موديفيتيمس` | `xdist.remote.WorkerInteractor.pytest_collection_modifyitems` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_وارنينج_ريكورديد` | `xdist.remote.WorkerInteractor.pytest_warning_recorded` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_بيتيست_ينتيرناليرور` | `xdist.remote.WorkerInteractor.pytest_internalerror` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_ستيل` | `xdist.remote.WorkerInteractor.steal` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_سينديفينت` | `xdist.remote.WorkerInteractor.sendevent` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_شغّل_واحد_تيست` | `xdist.remote.WorkerInteractor.run_one_test` | دالة |
| `إكس_ديست_ريموت_وركير_ينتيراكتور_هاندل_كوماند` | `xdist.remote.WorkerInteractor.handle_command` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج` | `xdist.scheduler.protocol.Scheduling` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_أضف_نود` | `xdist.scheduler.protocol.Scheduling.add_node` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_أضف_نود_كوليكتيون` | `xdist.scheduler.protocol.Scheduling.add_node_collection` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود` | `xdist.scheduler.protocol.Scheduling.remove_pending_tests_from_node` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_احذف_نود` | `xdist.scheduler.protocol.Scheduling.remove_node` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_ستشيدول` | `xdist.scheduler.protocol.Scheduling.schedule` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_مارك_تيست_بيندينج` | `xdist.scheduler.protocol.Scheduling.mark_test_pending` | دالة |
| `إكس_ديست_ستشيدولير_بروتوكول_ستشيدولينج_مارك_تيست_كومبليت` | `xdist.scheduler.protocol.Scheduling.mark_test_complete` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج` | `xdist.scheduler.load.LoadScheduling` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_أضف_نود` | `xdist.scheduler.load.LoadScheduling.add_node` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_أضف_نود_كوليكتيون` | `xdist.scheduler.load.LoadScheduling.add_node_collection` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود` | `xdist.scheduler.load.LoadScheduling.remove_pending_tests_from_node` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_احذف_نود` | `xdist.scheduler.load.LoadScheduling.remove_node` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_تشيك_ستشيدول` | `xdist.scheduler.load.LoadScheduling.check_schedule` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_ستشيدول` | `xdist.scheduler.load.LoadScheduling.schedule` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_مارك_تيست_بيندينج` | `xdist.scheduler.load.LoadScheduling.mark_test_pending` | دالة |
| `إكس_ديست_ستشيدولير_حمّل_حمّل_ستشيدولينج_مارك_تيست_كومبليت` | `xdist.scheduler.load.LoadScheduling.mark_test_complete` | دالة |
| `إكس_ديست_ستشيدولير_لودجراوب_حمّل_جمّع_ستشيدولينج` | `xdist.scheduler.loadgroup.LoadGroupScheduling` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج` | `xdist.scheduler.loadscope.LoadScopeScheduling` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_أضف_نود` | `xdist.scheduler.loadscope.LoadScopeScheduling.add_node` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_أضف_نود_كوليكتيون` | `xdist.scheduler.loadscope.LoadScopeScheduling.add_node_collection` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود` | `xdist.scheduler.loadscope.LoadScopeScheduling.remove_pending_tests_from_node` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_احذف_نود` | `xdist.scheduler.loadscope.LoadScopeScheduling.remove_node` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_ستشيدول` | `xdist.scheduler.loadscope.LoadScopeScheduling.schedule` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_مارك_تيست_بيندينج` | `xdist.scheduler.loadscope.LoadScopeScheduling.mark_test_pending` | دالة |
| `إكس_ديست_ستشيدولير_لودسكوب_حمّل_سكوب_ستشيدولينج_مارك_تيست_كومبليت` | `xdist.scheduler.loadscope.LoadScopeScheduling.mark_test_complete` | دالة |
| `إكس_ديست_ستشيدولير_لودفيل_حمّل_ملف_ستشيدولينج` | `xdist.scheduler.loadfile.LoadFileScheduling` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_نود_بيندينج` | `xdist.scheduler.worksteal.NodePending` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج` | `xdist.scheduler.worksteal.WorkStealingScheduling` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_أضف_نود` | `xdist.scheduler.worksteal.WorkStealingScheduling.add_node` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_أضف_نود_كوليكتيون` | `xdist.scheduler.worksteal.WorkStealingScheduling.add_node_collection` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود` | `xdist.scheduler.worksteal.WorkStealingScheduling.remove_pending_tests_from_node` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_احذف_نود` | `xdist.scheduler.worksteal.WorkStealingScheduling.remove_node` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_تشيك_ستشيدول` | `xdist.scheduler.worksteal.WorkStealingScheduling.check_schedule` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_ستشيدول` | `xdist.scheduler.worksteal.WorkStealingScheduling.schedule` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_مارك_تيست_بيندينج` | `xdist.scheduler.worksteal.WorkStealingScheduling.mark_test_pending` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_ورك_ستيلينج_ستشيدولينج_مارك_تيست_كومبليت` | `xdist.scheduler.worksteal.WorkStealingScheduling.mark_test_complete` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج` | `xdist.scheduler.each.EachScheduling` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_أضف_نود` | `xdist.scheduler.each.EachScheduling.add_node` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_أضف_نود_كوليكتيون` | `xdist.scheduler.each.EachScheduling.add_node_collection` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_احذف_بيندينج_تيستس_فروم_نود` | `xdist.scheduler.each.EachScheduling.remove_pending_tests_from_node` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_احذف_نود` | `xdist.scheduler.each.EachScheduling.remove_node` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_ستشيدول` | `xdist.scheduler.each.EachScheduling.schedule` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_مارك_تيست_بيندينج` | `xdist.scheduler.each.EachScheduling.mark_test_pending` | دالة |
| `إكس_ديست_ستشيدولير_يتش_يتش_ستشيدولينج_مارك_تيست_كومبليت` | `xdist.scheduler.each.EachScheduling.mark_test_complete` | دالة |
| `إكس_ديست_لوبونفيل_بيتيست_ادوبتيون` | `xdist.looponfail.pytest_addoption` | دالة |
| `إكس_ديست_لوبونفيل_بيتيست_كمدلين_مين` | `xdist.looponfail.pytest_cmdline_main` | دالة |
| `إكس_ديست_لوبونفيل_حالة_ريكوردير` | `xdist.looponfail.StatRecorder` | دالة |
| `إكس_ديست_لوبونفيل_حالة_ريكوردير_تشيك` | `xdist.looponfail.StatRecorder.check` | دالة |
| `إكس_ديست_لوبونفيل_حالة_ريكوردير_ريك` | `xdist.looponfail.StatRecorder.rec` | دالة |
| `إكس_ديست_لوبونفيل_حالة_ريكوردير_فيل` | `xdist.looponfail.StatRecorder.fil` | دالة |
| `إكس_ديست_لوبونفيل_حالة_ريكوردير_ويتونتشانج` | `xdist.looponfail.StatRecorder.waitonchange` | دالة |
| `إكس_ديست_لوبونفيل_ريبر_بيتيست_لوبونفيلينفو` | `xdist.looponfail.repr_pytest_looponfailinfo` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول` | `xdist.looponfail.RemoteControl` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_تراك` | `xdist.looponfail.RemoteControl.trace` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_رونسيسيون` | `xdist.looponfail.RemoteControl.runsession` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_سيتوب` | `xdist.looponfail.RemoteControl.setup` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_لوب_ونك` | `xdist.looponfail.RemoteControl.loop_once` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_ينسور_تيردون` | `xdist.looponfail.RemoteControl.ensure_teardown` | دالة |
| `إكس_ديست_لوبونفيل_ريموت_كونترول_ينيتجاتيوي` | `xdist.looponfail.RemoteControl.initgateway` | دالة |
| `إكس_ديست_لوبونفيل_لوبونفيل_مين` | `xdist.looponfail.looponfail_main` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون` | `xdist.looponfail.WorkerFailSession` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_DEBUG` | `xdist.looponfail.WorkerFailSession.DEBUG` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_رونتيست_لوجريبورت` | `xdist.looponfail.WorkerFailSession.pytest_runtest_logreport` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_كوليكتريبورت` | `xdist.looponfail.WorkerFailSession.pytest_collectreport` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_بيتيست_كوليكتيون` | `xdist.looponfail.WorkerFailSession.pytest_collection` | دالة |
| `إكس_ديست_لوبونفيل_وركير_فيل_سيسيون_مين` | `xdist.looponfail.WorkerFailSession.main` | دالة |
| `إكس_ديست_لوبونفيل_ينيت_وركير_سيسيون` | `xdist.looponfail.init_worker_session` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_تيستنوديدون` | `xdist.newhooks.pytest_testnodedown` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_تيستنوديريدي` | `xdist.newhooks.pytest_testnodeready` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_اوتو_نوم_وركيرس` | `xdist.newhooks.pytest_xdist_auto_num_workers` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_جيتريموتيمودول` | `xdist.newhooks.pytest_xdist_getremotemodule` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_رسينكستارت` | `xdist.newhooks.pytest_xdist_rsyncstart` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_رسينكفينيش` | `xdist.newhooks.pytest_xdist_rsyncfinish` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_سيتوبنوديس` | `xdist.newhooks.pytest_xdist_setupnodes` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_ماك_ستشيدولير` | `xdist.newhooks.pytest_xdist_make_scheduler` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_نود_كوليكتيون_فينيشيد` | `xdist.newhooks.pytest_xdist_node_collection_finished` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كسديست_نيوجاتيوي` | `xdist.newhooks.pytest_xdist_newgateway` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_كونفيجور_نود` | `xdist.newhooks.pytest_configure_node` | دالة |
| `إكس_ديست_نيوهوكس_بيتيست_هاندليكراشيتيم` | `xdist.newhooks.pytest_handlecrashitem` | دالة |
| `إكس_ديست_وركيرماناج_بارس_تكس_سبيك_إعداد` | `xdist.workermanage.parse_tx_spec_config` | دالة |
| `إكس_ديست_وركيرماناج_ماركير` | `xdist.workermanage.Marker` | دالة |
| `إكس_ديست_وركيرماناج_ماك_ريلتوروت` | `xdist.workermanage.make_reltoroot` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير` | `xdist.workermanage.NodeManager` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير_تيردون_نوديس` | `xdist.workermanage.NodeManager.teardown_nodes` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير_رسينك` | `xdist.workermanage.NodeManager.rsync` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير_رسينك_روتس` | `xdist.workermanage.NodeManager.rsync_roots` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير_سيتوب_نود` | `xdist.workermanage.NodeManager.setup_node` | دالة |
| `إكس_ديست_وركيرماناج_نود_ماناجير_سيتوب_نوديس` | `xdist.workermanage.NodeManager.setup_nodes` | دالة |
| `إكس_ديست_وركيرماناج_هوست_R_تزامن` | `xdist.workermanage.HostRSync` | دالة |
| `إكس_ديست_وركيرماناج_هوست_R_تزامن_أضف_تارجيت_هوست` | `xdist.workermanage.HostRSync.add_target_host` | دالة |
| `إكس_ديست_وركيرماناج_هوست_R_تزامن_صفّي` | `xdist.workermanage.HostRSync.filter` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير` | `xdist.workermanage.WorkerController` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_بروسيس_فروم_ريموت` | `xdist.workermanage.WorkerController.process_from_remote` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_سيتوب` | `xdist.workermanage.WorkerController.setup` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_رونتيست_سوم` | `xdist.workermanage.WorkerController.send_runtest_some` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_رونتيست_كل` | `xdist.workermanage.WorkerController.send_runtest_all` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_سيند_ستيل` | `xdist.workermanage.WorkerController.send_steal` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_سيندكوماند` | `xdist.workermanage.WorkerController.sendcommand` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_شوتدون` | `xdist.workermanage.WorkerController.shutdown` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_نوتيفي_ينبروك` | `xdist.workermanage.WorkerController.notify_inproc` | دالة |
| `إكس_ديست_وركيرماناج_وركير_كونترولير_ينسور_تيردون` | `xdist.workermanage.WorkerController.ensure_teardown` | دالة |
| `إكس_ديست_وركيرماناج_ونسيرياليز_وارنينج_ميساج` | `xdist.workermanage.unserialize_warning_message` | دالة |
| `إكس_ديست_ستشيدولير_وركستيل_MIN_بيندينج` | `xdist.scheduler.worksteal.MIN_PENDING` | ثابت |
| `إكس_ديست_نيوهوكس_TYPE_تشيكينج` | `xdist.newhooks.TYPE_CHECKING` | ثابت |
| `إكس_ديست_وركيرماناج_نود_ماناجير_EXIT_مهلة` | `xdist.workermanage.NodeManager.EXIT_TIMEOUT` | ثابت |
