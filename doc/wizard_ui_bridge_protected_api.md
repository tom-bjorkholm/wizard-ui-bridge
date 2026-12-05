# Table of Contents

* [wizard\_ui\_bridge](#wizard_ui_bridge)
  * [\_\_getattr\_\_](#wizard_ui_bridge.__getattr__)
* [wizard\_ui\_bridge.\_path](#wizard_ui_bridge._path)
  * [\_start\_dir](#wizard_ui_bridge._path._start_dir)
  * [\_start\_value](#wizard_ui_bridge._path._start_value)
  * [\_new\_child\_prefix](#wizard_ui_bridge._path._new_child_prefix)
  * [\_selection\_text](#wizard_ui_bridge._path._selection_text)
  * [\_seed\_path](#wizard_ui_bridge._path._seed_path)
  * [\_PathPick](#wizard_ui_bridge._path._PathPick)
    * [pick\_widgets](#wizard_ui_bridge._path._PathPick.pick_widgets)
    * [\_file\_selected](#wizard_ui_bridge._path._PathPick._file_selected)
    * [\_dir\_selected](#wizard_ui_bridge._path._PathPick._dir_selected)
    * [\_input\_entered](#wizard_ui_bridge._path._PathPick._input_entered)
    * [action\_submit](#wizard_ui_bridge._path._PathPick.action_submit)
    * [\_fill\_input](#wizard_ui_bridge._path._PathPick._fill_input)
    * [\_confirm](#wizard_ui_bridge._path._PathPick._confirm)
  * [\_PickerScreen](#wizard_ui_bridge._path._PickerScreen)
    * [\_\_init\_\_](#wizard_ui_bridge._path._PickerScreen.__init__)
    * [compose](#wizard_ui_bridge._path._PickerScreen.compose)
    * [\_submit\_clicked](#wizard_ui_bridge._path._PickerScreen._submit_clicked)
    * [\_cancel\_clicked](#wizard_ui_bridge._path._PickerScreen._cancel_clicked)
    * [action\_cancel](#wizard_ui_bridge._path._PickerScreen.action_cancel)
    * [\_confirm](#wizard_ui_bridge._path._PickerScreen._confirm)
* [wizard\_ui\_bridge.\_ask\_cell](#wizard_ui_bridge._ask_cell)
  * [ask\_cell\_value](#wizard_ui_bridge._ask_cell.ask_cell_value)
  * [\_AskText](#wizard_ui_bridge._ask_cell._AskText)
    * [\_\_call\_\_](#wizard_ui_bridge._ask_cell._AskText.__call__)
  * [ask\_typed](#wizard_ui_bridge._ask_cell.ask_typed)
  * [\_ask\_basic\_value](#wizard_ui_bridge._ask_cell._ask_basic_value)
  * [\_ask\_text\_value](#wizard_ui_bridge._ask_cell._ask_text_value)
  * [\_ask\_int\_value](#wizard_ui_bridge._ask_cell._ask_int_value)
  * [\_ask\_yes\_no\_value](#wizard_ui_bridge._ask_cell._ask_yes_no_value)
  * [\_ask\_choice\_value](#wizard_ui_bridge._ask_cell._ask_choice_value)
  * [\_warn\_not\_nullable](#wizard_ui_bridge._ask_cell._warn_not_nullable)
  * [\_ask\_multi\_value](#wizard_ui_bridge._ask_cell._ask_multi_value)
* [wizard\_ui\_bridge.form\_defs](#wizard_ui_bridge.form_defs)
  * [value\_out\_of\_range](#wizard_ui_bridge.form_defs.value_out_of_range)
  * [AskFieldCommon](#wizard_ui_bridge.form_defs.AskFieldCommon)
  * [AskTextField](#wizard_ui_bridge.form_defs.AskTextField)
  * [AskIntField](#wizard_ui_bridge.form_defs.AskIntField)
  * [AskPathField](#wizard_ui_bridge.form_defs.AskPathField)
  * [AskYesNoField](#wizard_ui_bridge.form_defs.AskYesNoField)
  * [AskChoiceField](#wizard_ui_bridge.form_defs.AskChoiceField)
  * [AskMultiChoiceField](#wizard_ui_bridge.form_defs.AskMultiChoiceField)
  * [AskFloatField](#wizard_ui_bridge.form_defs.AskFloatField)
  * [AskDateField](#wizard_ui_bridge.form_defs.AskDateField)
  * [AskTimeField](#wizard_ui_bridge.form_defs.AskTimeField)
  * [AskDateTimeField](#wizard_ui_bridge.form_defs.AskDateTimeField)
  * [AskDurationField](#wizard_ui_bridge.form_defs.AskDurationField)
  * [ALL\_ASK\_FIELD\_TYPES](#wizard_ui_bridge.form_defs.ALL_ASK_FIELD_TYPES)
  * [AnswerTextField](#wizard_ui_bridge.form_defs.AnswerTextField)
  * [AnswerIntField](#wizard_ui_bridge.form_defs.AnswerIntField)
  * [AnswerPathField](#wizard_ui_bridge.form_defs.AnswerPathField)
  * [AnswerYesNoField](#wizard_ui_bridge.form_defs.AnswerYesNoField)
  * [AnswerChoiceField](#wizard_ui_bridge.form_defs.AnswerChoiceField)
  * [AnswerMultiChoiceField](#wizard_ui_bridge.form_defs.AnswerMultiChoiceField)
  * [AnswerFloatField](#wizard_ui_bridge.form_defs.AnswerFloatField)
  * [AnswerDateField](#wizard_ui_bridge.form_defs.AnswerDateField)
  * [AnswerTimeField](#wizard_ui_bridge.form_defs.AnswerTimeField)
  * [AnswerDateTimeField](#wizard_ui_bridge.form_defs.AnswerDateTimeField)
  * [AnswerDurationField](#wizard_ui_bridge.form_defs.AnswerDurationField)
  * [PartFormValidationResult](#wizard_ui_bridge.form_defs.PartFormValidationResult)
* [wizard\_ui\_bridge.console](#wizard_ui_bridge.console)
  * [WizardUiBridgeConsole](#wizard_ui_bridge.console.WizardUiBridgeConsole)
    * [\_\_init\_\_](#wizard_ui_bridge.console.WizardUiBridgeConsole.__init__)
    * [ask\_text](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_text)
    * [supports\_form\_field](#wizard_ui_bridge.console.WizardUiBridgeConsole.supports_form_field)
    * [ask\_yes\_no](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_yes_no)
    * [ask\_table](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_table)
    * [\_ask\_raw](#wizard_ui_bridge.console.WizardUiBridgeConsole._ask_raw)
    * [ask\_choice](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.console.WizardUiBridgeConsole.ask_multi)
    * [\_prompt](#wizard_ui_bridge.console.WizardUiBridgeConsole._prompt)
    * [\_emit\_question](#wizard_ui_bridge.console.WizardUiBridgeConsole._emit_question)
    * [\_read\_answer](#wizard_ui_bridge.console.WizardUiBridgeConsole._read_answer)
    * [\_read\_sensitive](#wizard_ui_bridge.console.WizardUiBridgeConsole._read_sensitive)
    * [error\_file](#wizard_ui_bridge.console.WizardUiBridgeConsole.error_file)
    * [show](#wizard_ui_bridge.console.WizardUiBridgeConsole.show)
  * [\_raise\_for\_navigation](#wizard_ui_bridge.console._raise_for_navigation)
  * [\_to\_index](#wizard_ui_bridge.console._to_index)
  * [\_single\_index](#wizard_ui_bridge.console._single_index)
  * [\_menu\_lines](#wizard_ui_bridge.console._menu_lines)
  * [\_mark](#wizard_ui_bridge.console._mark)
  * [\_multi\_question](#wizard_ui_bridge.console._multi_question)
* [wizard\_ui\_bridge.\_start](#wizard_ui_bridge._start)
  * [StartKwargs](#wizard_ui_bridge._start.StartKwargs)
  * [StartArgs](#wizard_ui_bridge._start.StartArgs)
  * [start\_args](#wizard_ui_bridge._start.start_args)
* [wizard\_ui\_bridge.matrix\_helpers](#wizard_ui_bridge.matrix_helpers)
  * [cell\_at](#wizard_ui_bridge.matrix_helpers.cell_at)
  * [\_listed\_cell](#wizard_ui_bridge.matrix_helpers._listed_cell)
  * [valid\_cell\_prefills](#wizard_ui_bridge.matrix_helpers.valid_cell_prefills)
  * [\_input\_cell](#wizard_ui_bridge.matrix_helpers._input_cell)
  * [\_where](#wizard_ui_bridge.matrix_helpers._where)
  * [row\_label](#wizard_ui_bridge.matrix_helpers.row_label)
  * [column\_label](#wizard_ui_bridge.matrix_helpers.column_label)
  * [\_nearest\_label](#wizard_ui_bridge.matrix_helpers._nearest_label)
  * [cell\_name](#wizard_ui_bridge.matrix_helpers.cell_name)
  * [row\_name](#wizard_ui_bridge.matrix_helpers.row_name)
  * [column\_name](#wizard_ui_bridge.matrix_helpers.column_name)
  * [message\_name](#wizard_ui_bridge.matrix_helpers.message_name)
  * [compact\_width](#wizard_ui_bridge.matrix_helpers.compact_width)
* [wizard\_ui\_bridge.\_help](#wizard_ui_bridge._help)
  * [HelpKwargs](#wizard_ui_bridge._help.HelpKwargs)
  * [help\_kwargs](#wizard_ui_bridge._help.help_kwargs)
  * [warn\_deprecated](#wizard_ui_bridge._help.warn_deprecated)
  * [accepts\_keyword](#wizard_ui_bridge._help.accepts_keyword)
* [wizard\_ui\_bridge.matrix\_cell\_defs](#wizard_ui_bridge.matrix_cell_defs)
  * [\_OrderedValue](#wizard_ui_bridge.matrix_cell_defs._OrderedValue)
    * [\_\_lt\_\_](#wizard_ui_bridge.matrix_cell_defs._OrderedValue.__lt__)
    * [\_\_gt\_\_](#wizard_ui_bridge.matrix_cell_defs._OrderedValue.__gt__)
  * [value\_out\_of\_range](#wizard_ui_bridge.matrix_cell_defs.value_out_of_range)
  * [has\_time\_zone](#wizard_ui_bridge.matrix_cell_defs.has_time_zone)
  * [check\_bounds](#wizard_ui_bridge.matrix_cell_defs.check_bounds)
  * [\_check\_typable](#wizard_ui_bridge.matrix_cell_defs._check_typable)
  * [AskCellCommon](#wizard_ui_bridge.matrix_cell_defs.AskCellCommon)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskCellCommon.__post_init__)
  * [AskLabelCell](#wizard_ui_bridge.matrix_cell_defs.AskLabelCell)
  * [AskTextCell](#wizard_ui_bridge.matrix_cell_defs.AskTextCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskTextCell.__post_init__)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskTextCell.start_or_default)
  * [AskRangeCell](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell.__post_init__)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell.start_or_default)
    * [\_check\_kind](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell._check_kind)
    * [given\_values](#wizard_ui_bridge.matrix_cell_defs.AskRangeCell.given_values)
  * [AskIntCell](#wizard_ui_bridge.matrix_cell_defs.AskIntCell)
  * [AskPathCell](#wizard_ui_bridge.matrix_cell_defs.AskPathCell)
  * [AskYesNoCell](#wizard_ui_bridge.matrix_cell_defs.AskYesNoCell)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskYesNoCell.start_or_default)
  * [AskChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AskChoiceCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.__post_init__)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.start_or_default)
  * [AskMultiChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.__post_init__)
    * [start\_or\_default](#wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.start_or_default)
  * [AskFloatCell](#wizard_ui_bridge.matrix_cell_defs.AskFloatCell)
  * [AskDateCell](#wizard_ui_bridge.matrix_cell_defs.AskDateCell)
    * [\_check\_kind](#wizard_ui_bridge.matrix_cell_defs.AskDateCell._check_kind)
  * [AskTimeCell](#wizard_ui_bridge.matrix_cell_defs.AskTimeCell)
  * [AskDateTimeCell](#wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell)
    * [\_check\_kind](#wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell._check_kind)
  * [AskDurationCell](#wizard_ui_bridge.matrix_cell_defs.AskDurationCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_cell_defs.AskDurationCell.__post_init__)
  * [ALL\_ASK\_CELL\_TYPES](#wizard_ui_bridge.matrix_cell_defs.ALL_ASK_CELL_TYPES)
  * [AnswerTextCell](#wizard_ui_bridge.matrix_cell_defs.AnswerTextCell)
  * [AnswerIntCell](#wizard_ui_bridge.matrix_cell_defs.AnswerIntCell)
  * [AnswerPathCell](#wizard_ui_bridge.matrix_cell_defs.AnswerPathCell)
  * [AnswerYesNoCell](#wizard_ui_bridge.matrix_cell_defs.AnswerYesNoCell)
  * [AnswerChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AnswerChoiceCell)
  * [AnswerMultiChoiceCell](#wizard_ui_bridge.matrix_cell_defs.AnswerMultiChoiceCell)
  * [AnswerFloatCell](#wizard_ui_bridge.matrix_cell_defs.AnswerFloatCell)
  * [AnswerDateCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDateCell)
  * [AnswerTimeCell](#wizard_ui_bridge.matrix_cell_defs.AnswerTimeCell)
  * [AnswerDateTimeCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDateTimeCell)
  * [AnswerDurationCell](#wizard_ui_bridge.matrix_cell_defs.AnswerDurationCell)
* [wizard\_ui\_bridge.arg\_types](#wizard_ui_bridge.arg_types)
  * [AskReader](#wizard_ui_bridge.arg_types.AskReader)
    * [\_\_call\_\_](#wizard_ui_bridge.arg_types.AskReader.__call__)
  * [WizardNavigation](#wizard_ui_bridge.arg_types.WizardNavigation)
  * [WizardBack](#wizard_ui_bridge.arg_types.WizardBack)
  * [WizardCancelLevel](#wizard_ui_bridge.arg_types.WizardCancelLevel)
  * [WizardAbort](#wizard_ui_bridge.arg_types.WizardAbort)
  * [WizardPathKind](#wizard_ui_bridge.arg_types.WizardPathKind)
  * [check\_nullable](#wizard_ui_bridge.arg_types.check_nullable)
  * [check\_choices](#wizard_ui_bridge.arg_types.check_choices)
  * [check\_choice\_args](#wizard_ui_bridge.arg_types.check_choice_args)
  * [check\_multi\_args](#wizard_ui_bridge.arg_types.check_multi_args)
  * [\_check\_selection](#wizard_ui_bridge.arg_types._check_selection)
  * [PathAskOptions](#wizard_ui_bridge.arg_types.PathAskOptions)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.arg_types.PathAskOptions.__post_init__)
    * [start\_or\_default](#wizard_ui_bridge.arg_types.PathAskOptions.start_or_default)
  * [TableColumn](#wizard_ui_bridge.arg_types.TableColumn)
  * [TableCell](#wizard_ui_bridge.arg_types.TableCell)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.arg_types.TableCell.__post_init__)
* [wizard\_ui\_bridge.matrix\_defs](#wizard_ui_bridge.matrix_defs)
  * [CellPosition](#wizard_ui_bridge.matrix_defs.CellPosition)
  * [MatrixDimension](#wizard_ui_bridge.matrix_defs.MatrixDimension)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_defs.MatrixDimension.__post_init__)
  * [MatrixDimensions](#wizard_ui_bridge.matrix_defs.MatrixDimensions)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.matrix_defs.MatrixDimensions.__post_init__)
    * [fixed](#wizard_ui_bridge.matrix_defs.MatrixDimensions.fixed)
  * [PartMatrixValidationRes](#wizard_ui_bridge.matrix_defs.PartMatrixValidationRes)
  * [MatrixConsoleQuestion](#wizard_ui_bridge.matrix_defs.MatrixConsoleQuestion)
  * [MatrixRequest](#wizard_ui_bridge.matrix_defs.MatrixRequest)
* [wizard\_ui\_bridge.form\_helpers](#wizard_ui_bridge.form_helpers)
  * [live\_validator\_of](#wizard_ui_bridge.form_helpers.live_validator_of)
  * [\_as\_live](#wizard_ui_bridge.form_helpers._as_live)
  * [nullable\_choice](#wizard_ui_bridge.form_helpers.nullable_choice)
  * [unanswered\_value](#wizard_ui_bridge.form_helpers.unanswered_value)
  * [initial\_answer](#wizard_ui_bridge.form_helpers.initial_answer)
  * [\_starting\_value](#wizard_ui_bridge.form_helpers._starting_value)
  * [answer\_of](#wizard_ui_bridge.form_helpers.answer_of)
  * [\_optional](#wizard_ui_bridge.form_helpers._optional)
  * [\_float\_value](#wizard_ui_bridge.form_helpers._float_value)
  * [\_text\_like\_answer](#wizard_ui_bridge.form_helpers._text_like_answer)
  * [\_choice\_answer](#wizard_ui_bridge.form_helpers._choice_answer)
  * [\_number\_answer](#wizard_ui_bridge.form_helpers._number_answer)
  * [\_temporal\_answer](#wizard_ui_bridge.form_helpers._temporal_answer)
  * [valid\_prefills](#wizard_ui_bridge.form_helpers.valid_prefills)
  * [\_check\_row](#wizard_ui_bridge.form_helpers._check_row)
  * [prefill\_value](#wizard_ui_bridge.form_helpers.prefill_value)
  * [\_ordered\_prefill](#wizard_ui_bridge.form_helpers._ordered_prefill)
  * [\_multi\_prefill](#wizard_ui_bridge.form_helpers._multi_prefill)
  * [\_need](#wizard_ui_bridge.form_helpers._need)
  * [\_bad\_type](#wizard_ui_bridge.form_helpers._bad_type)
  * [prefilled\_field](#wizard_ui_bridge.form_helpers.prefilled_field)
  * [kept\_secret](#wizard_ui_bridge.form_helpers.kept_secret)
  * [typed\_prefill](#wizard_ui_bridge.form_helpers.typed_prefill)
  * [\_start\_a](#wizard_ui_bridge.form_helpers._start_a)
  * [\_start\_b](#wizard_ui_bridge.form_helpers._start_b)
* [wizard\_ui\_bridge.bridge](#wizard_ui_bridge.bridge)
  * [WizardUiBridge](#wizard_ui_bridge.bridge.WizardUiBridge)
    * [ask\_text](#wizard_ui_bridge.bridge.WizardUiBridge.ask_text)
    * [ask\_int](#wizard_ui_bridge.bridge.WizardUiBridge.ask_int)
    * [ask\_path](#wizard_ui_bridge.bridge.WizardUiBridge.ask_path)
    * [ask\_yes\_no](#wizard_ui_bridge.bridge.WizardUiBridge.ask_yes_no)
    * [ask\_choice](#wizard_ui_bridge.bridge.WizardUiBridge.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.bridge.WizardUiBridge.ask_multi)
    * [ask\_table](#wizard_ui_bridge.bridge.WizardUiBridge.ask_table)
    * [ask\_form](#wizard_ui_bridge.bridge.WizardUiBridge.ask_form)
    * [supports\_form\_field](#wizard_ui_bridge.bridge.WizardUiBridge.supports_form_field)
    * [ask\_form\_w\_fake](#wizard_ui_bridge.bridge.WizardUiBridge.ask_form_w_fake)
    * [ask\_matrix\_form](#wizard_ui_bridge.bridge.WizardUiBridge.ask_matrix_form)
    * [\_show\_question](#wizard_ui_bridge.bridge.WizardUiBridge._show_question)
    * [\_fill\_form](#wizard_ui_bridge.bridge.WizardUiBridge._fill_form)
    * [\_prev\_field](#wizard_ui_bridge.bridge.WizardUiBridge._prev_field)
    * [\_form\_feedback](#wizard_ui_bridge.bridge.WizardUiBridge._form_feedback)
    * [\_ask\_field](#wizard_ui_bridge.bridge.WizardUiBridge._ask_field)
    * [error\_file](#wizard_ui_bridge.bridge.WizardUiBridge.error_file)
    * [show](#wizard_ui_bridge.bridge.WizardUiBridge.show)
  * [\_text\_of](#wizard_ui_bridge.bridge._text_of)
* [wizard\_ui\_bridge.duration\_style](#wizard_ui_bridge.duration_style)
  * [DurationFormat](#wizard_ui_bridge.duration_style.DurationFormat)
  * [DurationStyle](#wizard_ui_bridge.duration_style.DurationStyle)
    * [\_\_post\_init\_\_](#wizard_ui_bridge.duration_style.DurationStyle.__post_init__)
  * [\_largest\_rank](#wizard_ui_bridge.duration_style._largest_rank)
  * [\_check\_formats](#wizard_ui_bridge.duration_style._check_formats)
  * [\_Part](#wizard_ui_bridge.duration_style._Part)
  * [duration\_hint](#wizard_ui_bridge.duration_style.duration_hint)
  * [parse\_duration](#wizard_ui_bridge.duration_style.parse_duration)
  * [\_split](#wizard_ui_bridge.duration_style._split)
  * [\_number](#wizard_ui_bridge.duration_style._number)
  * [\_total](#wizard_ui_bridge.duration_style._total)
  * [\_broken\_rule](#wizard_ui_bridge.duration_style._broken_rule)
  * [\_not\_accepted](#wizard_ui_bridge.duration_style._not_accepted)
  * [\_too\_large](#wizard_ui_bridge.duration_style._too_large)
  * [\_complete](#wizard_ui_bridge.duration_style._complete)
  * [format\_duration](#wizard_ui_bridge.duration_style.format_duration)
  * [\_leading\_format](#wizard_ui_bridge.duration_style._leading_format)
  * [\_day\_parts](#wizard_ui_bridge.duration_style._day_parts)
  * [\_fraction](#wizard_ui_bridge.duration_style._fraction)
  * [\_seconds\_text](#wizard_ui_bridge.duration_style._seconds_text)
  * [\_hours\_text](#wizard_ui_bridge.duration_style._hours_text)
  * [\_clock\_text](#wizard_ui_bridge.duration_style._clock_text)
  * [rewrite\_duration](#wizard_ui_bridge.duration_style.rewrite_duration)
* [wizard\_ui\_bridge.factory](#wizard_ui_bridge.factory)
  * [textual\_installed](#wizard_ui_bridge.factory.textual_installed)
  * [load\_textual\_bridge](#wizard_ui_bridge.factory.load_textual_bridge)
  * [UiBridgeType](#wizard_ui_bridge.factory.UiBridgeType)
  * [make\_text\_ui\_bridge](#wizard_ui_bridge.factory.make_text_ui_bridge)
  * [\_is\_tty](#wizard_ui_bridge.factory._is_tty)
* [wizard\_ui\_bridge.\_table](#wizard_ui_bridge._table)
  * [\_ADD\_ROW](#wizard_ui_bridge._table._ADD_ROW)
  * [\_DEL\_ROW](#wizard_ui_bridge._table._DEL_ROW)
  * [\_VarTable](#wizard_ui_bridge._table._VarTable)
    * [\_\_init\_\_](#wizard_ui_bridge._table._VarTable.__init__)
    * [step](#wizard_ui_bridge._table._VarTable.step)
    * [\_accepted](#wizard_ui_bridge._table._VarTable._accepted)
    * [\_empty\_required](#wizard_ui_bridge._table._VarTable._empty_required)
    * [\_menu\_help](#wizard_ui_bridge._table._VarTable._menu_help)
    * [\_add](#wizard_ui_bridge._table._VarTable._add)
    * [\_delete](#wizard_ui_bridge._table._VarTable._delete)
    * [\_edit](#wizard_ui_bridge._table._VarTable._edit)
    * [\_edit\_row](#wizard_ui_bridge._table._VarTable._edit_row)
    * [\_fill\_one](#wizard_ui_bridge._table._VarTable._fill_one)
    * [\_row\_cells](#wizard_ui_bridge._table._VarTable._row_cells)
    * [\_editable](#wizard_ui_bridge._table._VarTable._editable)
  * [\_run\_variable\_table](#wizard_ui_bridge._table._run_variable_table)
  * [\_overview\_lines](#wizard_ui_bridge._table._overview_lines)
  * [\_column\_widths](#wizard_ui_bridge._table._column_widths)
  * [\_overview\_line](#wizard_ui_bridge._table._overview_line)
  * [\_cell\_text](#wizard_ui_bridge._table._cell_text)
* [wizard\_ui\_bridge.\_textual\_matrix](#wizard_ui_bridge._textual_matrix)
  * [\_MatrixCell](#wizard_ui_bridge._textual_matrix._MatrixCell)
    * [answer](#wizard_ui_bridge._textual_matrix._MatrixCell.answer)
    * [error](#wizard_ui_bridge._textual_matrix._MatrixCell.error)
  * [\_build\_cell](#wizard_ui_bridge._textual_matrix._build_cell)
  * [\_label](#wizard_ui_bridge._textual_matrix._label)
  * [\_MatrixApp](#wizard_ui_bridge._textual_matrix._MatrixApp)
    * [\_\_init\_\_](#wizard_ui_bridge._textual_matrix._MatrixApp.__init__)
    * [answers](#wizard_ui_bridge._textual_matrix._MatrixApp.answers)
    * [compose](#wizard_ui_bridge._textual_matrix._MatrixApp.compose)
    * [\_resize\_buttons](#wizard_ui_bridge._textual_matrix._MatrixApp._resize_buttons)
    * [on\_mount](#wizard_ui_bridge._textual_matrix._MatrixApp.on_mount)
    * [\_input\_changed](#wizard_ui_bridge._textual_matrix._MatrixApp._input_changed)
    * [\_input\_blurred](#wizard_ui_bridge._textual_matrix._MatrixApp._input_blurred)
    * [\_select\_changed](#wizard_ui_bridge._textual_matrix._MatrixApp._select_changed)
    * [\_checkbox\_changed](#wizard_ui_bridge._textual_matrix._MatrixApp._checkbox_changed)
    * [\_multi\_changed](#wizard_ui_bridge._textual_matrix._MatrixApp._multi_changed)
    * [\_dialog\_clicked](#wizard_ui_bridge._textual_matrix._MatrixApp._dialog_clicked)
    * [\_submit\_clicked](#wizard_ui_bridge._textual_matrix._MatrixApp._submit_clicked)
    * [action\_submit](#wizard_ui_bridge._textual_matrix._MatrixApp.action_submit)
    * [\_add\_row](#wizard_ui_bridge._textual_matrix._MatrixApp._add_row)
    * [\_add\_column](#wizard_ui_bridge._textual_matrix._MatrixApp._add_column)
    * [\_remove\_row](#wizard_ui_bridge._textual_matrix._MatrixApp._remove_row)
    * [\_remove\_column](#wizard_ui_bridge._textual_matrix._MatrixApp._remove_column)
    * [\_new\_cell](#wizard_ui_bridge._textual_matrix._MatrixApp._new_cell)
    * [\_grid](#wizard_ui_bridge._textual_matrix._MatrixApp._grid)
    * [\_set\_grid\_columns](#wizard_ui_bridge._textual_matrix._MatrixApp._set_grid_columns)
    * [\_remove](#wizard_ui_bridge._textual_matrix._MatrixApp._remove)
    * [\_added](#wizard_ui_bridge._textual_matrix._MatrixApp._added)
    * [\_reshaped](#wizard_ui_bridge._textual_matrix._MatrixApp._reshaped)
    * [\_allowed](#wizard_ui_bridge._textual_matrix._MatrixApp._allowed)
    * [\_update\_resizers](#wizard_ui_bridge._textual_matrix._MatrixApp._update_resizers)
    * [\_settle](#wizard_ui_bridge._textual_matrix._MatrixApp._settle)
    * [\_changed](#wizard_ui_bridge._textual_matrix._MatrixApp._changed)
    * [\_show\_live](#wizard_ui_bridge._textual_matrix._MatrixApp._show_live)
    * [\_input\_of](#wizard_ui_bridge._textual_matrix._MatrixApp._input_of)
    * [\_validate](#wizard_ui_bridge._textual_matrix._MatrixApp._validate)
    * [\_apply\_disabled](#wizard_ui_bridge._textual_matrix._MatrixApp._apply_disabled)
    * [\_apply\_prefills](#wizard_ui_bridge._textual_matrix._MatrixApp._apply_prefills)
    * [\_first\_invalid](#wizard_ui_bridge._textual_matrix._MatrixApp._first_invalid)
    * [\_cell\_error](#wizard_ui_bridge._textual_matrix._MatrixApp._cell_error)
    * [\_report](#wizard_ui_bridge._textual_matrix._MatrixApp._report)
    * [\_focus\_first](#wizard_ui_bridge._textual_matrix._MatrixApp._focus_first)
    * [\_focusable](#wizard_ui_bridge._textual_matrix._MatrixApp._focusable)
    * [\_reveal](#wizard_ui_bridge._textual_matrix._MatrixApp._reveal)
    * [\_positions](#wizard_ui_bridge._textual_matrix._MatrixApp._positions)
    * [\_asks](#wizard_ui_bridge._textual_matrix._MatrixApp._asks)
    * [\_cell](#wizard_ui_bridge._textual_matrix._MatrixApp._cell)
* [wizard\_ui\_bridge.\_calendar](#wizard_ui_bridge._calendar)
  * [\_CalendarScreen](#wizard_ui_bridge._calendar._CalendarScreen)
    * [\_\_init\_\_](#wizard_ui_bridge._calendar._CalendarScreen.__init__)
    * [compose](#wizard_ui_bridge._calendar._CalendarScreen.compose)
    * [on\_mount](#wizard_ui_bridge._calendar._CalendarScreen.on_mount)
    * [\_show\_month](#wizard_ui_bridge._calendar._CalendarScreen._show_month)
    * [\_grid\_widgets](#wizard_ui_bridge._calendar._CalendarScreen._grid_widgets)
    * [\_day\_widget](#wizard_ui_bridge._calendar._CalendarScreen._day_widget)
    * [\_day\_disabled](#wizard_ui_bridge._calendar._CalendarScreen._day_disabled)
    * [\_pressed](#wizard_ui_bridge._calendar._CalendarScreen._pressed)
    * [action\_cancel](#wizard_ui_bridge._calendar._CalendarScreen.action_cancel)
    * [action\_step\_day](#wizard_ui_bridge._calendar._CalendarScreen.action_step_day)
    * [\_focus\_start\_day](#wizard_ui_bridge._calendar._CalendarScreen._focus_start_day)
    * [\_focused\_day](#wizard_ui_bridge._calendar._CalendarScreen._focused_day)
    * [\_focus\_day](#wizard_ui_bridge._calendar._CalendarScreen._focus_day)
    * [\_nearest\_enabled](#wizard_ui_bridge._calendar._CalendarScreen._nearest_enabled)
* [wizard\_ui\_bridge.calendar\_helpers](#wizard_ui_bridge.calendar_helpers)
  * [WEEKDAYS](#wizard_ui_bridge.calendar_helpers.WEEKDAYS)
  * [NAV\_ACTIONS](#wizard_ui_bridge.calendar_helpers.NAV_ACTIONS)
  * [month\_weeks](#wizard_ui_bridge.calendar_helpers.month_weeks)
  * [shift\_month](#wizard_ui_bridge.calendar_helpers.shift_month)
  * [day\_out\_of\_range](#wizard_ui_bridge.calendar_helpers.day_out_of_range)
  * [date\_of](#wizard_ui_bridge.calendar_helpers.date_of)
  * [calendar\_seed](#wizard_ui_bridge.calendar_helpers.calendar_seed)
  * [\_clamped](#wizard_ui_bridge.calendar_helpers._clamped)
  * [combined\_text](#wizard_ui_bridge.calendar_helpers.combined_text)
  * [\_field\_zone](#wizard_ui_bridge.calendar_helpers._field_zone)
* [wizard\_ui\_bridge.\_textual\_nav](#wizard_ui_bridge._textual_nav)
  * [\_NavApp](#wizard_ui_bridge._textual_nav._NavApp)
    * [\_\_init\_\_](#wizard_ui_bridge._textual_nav._NavApp.__init__)
    * [action\_nav\_back](#wizard_ui_bridge._textual_nav._NavApp.action_nav_back)
    * [action\_nav\_cancel](#wizard_ui_bridge._textual_nav._NavApp.action_nav_cancel)
* [wizard\_ui\_bridge.parse](#wizard_ui_bridge.parse)
  * [TYPED\_CELLS](#wizard_ui_bridge.parse.TYPED_CELLS)
  * [parse\_float](#wizard_ui_bridge.parse.parse_float)
  * [parse\_date](#wizard_ui_bridge.parse.parse_date)
  * [\_day\_end](#wizard_ui_bridge.parse._day_end)
  * [parse\_time](#wizard_ui_bridge.parse.parse_time)
  * [parse\_datetime](#wizard_ui_bridge.parse.parse_datetime)
  * [is\_typed](#wizard_ui_bridge.parse.is_typed)
  * [field\_hint](#wizard_ui_bridge.parse.field_hint)
  * [format\_value](#wizard_ui_bridge.parse.format_value)
  * [format\_optional](#wizard_ui_bridge.parse.format_optional)
  * [default\_text](#wizard_ui_bridge.parse.default_text)
  * [ordered\_range\_error](#wizard_ui_bridge.parse.ordered_range_error)
  * [resolve\_typed](#wizard_ui_bridge.parse.resolve_typed)
  * [\_resolve](#wizard_ui_bridge.parse._resolve)
  * [\_zone\_error](#wizard_ui_bridge.parse._zone_error)
  * [\_resolve\_duration](#wizard_ui_bridge.parse._resolve_duration)
  * [typed\_value](#wizard_ui_bridge.parse.typed_value)
  * [typed\_error](#wizard_ui_bridge.parse.typed_error)
  * [tidy\_text](#wizard_ui_bridge.parse.tidy_text)
  * [int\_answer](#wizard_ui_bridge.parse.int_answer)
  * [int\_value](#wizard_ui_bridge.parse.int_value)
  * [int\_error](#wizard_ui_bridge.parse.int_error)
* [wizard\_ui\_bridge.\_matrix\_console](#wizard_ui_bridge._matrix_console)
  * [\_Line](#wizard_ui_bridge._matrix_console._Line)
  * [\_Menu](#wizard_ui_bridge._matrix_console._Menu)
  * [ConsoleMatrix](#wizard_ui_bridge._matrix_console.ConsoleMatrix)
    * [\_\_init\_\_](#wizard_ui_bridge._matrix_console.ConsoleMatrix.__init__)
    * [run](#wizard_ui_bridge._matrix_console.ConsoleMatrix.run)
    * [\_first\_steps](#wizard_ui_bridge._matrix_console.ConsoleMatrix._first_steps)
    * [\_run\_step](#wizard_ui_bridge._matrix_console.ConsoleMatrix._run_step)
    * [\_in\_shape](#wizard_ui_bridge._matrix_console.ConsoleMatrix._in_shape)
    * [\_back](#wizard_ui_bridge._matrix_console.ConsoleMatrix._back)
    * [\_ask](#wizard_ui_bridge._matrix_console.ConsoleMatrix._ask)
    * [\_question](#wizard_ui_bridge._matrix_console.ConsoleMatrix._question)
    * [\_menu](#wizard_ui_bridge._matrix_console.ConsoleMatrix._menu)
    * [\_label](#wizard_ui_bridge._matrix_console.ConsoleMatrix._label)
    * [\_menu\_help](#wizard_ui_bridge._matrix_console.ConsoleMatrix._menu_help)
    * [\_words](#wizard_ui_bridge._matrix_console.ConsoleMatrix._words)
    * [\_fits](#wizard_ui_bridge._matrix_console.ConsoleMatrix._fits)
    * [\_resizable](#wizard_ui_bridge._matrix_console.ConsoleMatrix._resizable)
    * [\_has\_input](#wizard_ui_bridge._matrix_console.ConsoleMatrix._has_input)
    * [\_askable](#wizard_ui_bridge._matrix_console.ConsoleMatrix._askable)
    * [\_validate](#wizard_ui_bridge._matrix_console.ConsoleMatrix._validate)
    * [\_reshape](#wizard_ui_bridge._matrix_console.ConsoleMatrix._reshape)
    * [\_kept\_cell](#wizard_ui_bridge._matrix_console.ConsoleMatrix._kept_cell)
    * [\_kept\_answer](#wizard_ui_bridge._matrix_console.ConsoleMatrix._kept_answer)
    * [\_span](#wizard_ui_bridge._matrix_console.ConsoleMatrix._span)
    * [\_dimension](#wizard_ui_bridge._matrix_console.ConsoleMatrix._dimension)
    * [\_position](#wizard_ui_bridge._matrix_console.ConsoleMatrix._position)
  * [\_inside](#wizard_ui_bridge._matrix_console._inside)
  * [\_start\_answer](#wizard_ui_bridge._matrix_console._start_answer)
* [wizard\_ui\_bridge.\_fake](#wizard_ui_bridge._fake)
  * [TYPED\_FIELDS](#wizard_ui_bridge._fake.TYPED_FIELDS)
  * [\_FakeableBridge](#wizard_ui_bridge._fake._FakeableBridge)
    * [supports\_form\_field](#wizard_ui_bridge._fake._FakeableBridge.supports_form_field)
    * [ask\_form](#wizard_ui_bridge._fake._FakeableBridge.ask_form)
  * [LiveKwargs](#wizard_ui_bridge._fake.LiveKwargs)
  * [ask\_form\_faking](#wizard_ui_bridge._fake.ask_form_faking)
  * [\_kept\_secrets](#wizard_ui_bridge._fake._kept_secrets)
  * [live\_kwargs](#wizard_ui_bridge._fake.live_kwargs)
  * [\_plan](#wizard_ui_bridge._fake._plan)
  * [\_real\_answer](#wizard_ui_bridge._fake._real_answer)
  * [\_real\_answers](#wizard_ui_bridge._fake._real_answers)
  * [\_Wrapped](#wizard_ui_bridge._fake._Wrapped)
    * [\_\_init\_\_](#wizard_ui_bridge._fake._Wrapped.__init__)
    * [\_\_call\_\_](#wizard_ui_bridge._fake._Wrapped.__call__)
  * [\_convert\_prefills](#wizard_ui_bridge._fake._convert_prefills)
  * [\_fake\_guidance](#wizard_ui_bridge._fake._fake_guidance)
  * [typed\_answer](#wizard_ui_bridge._fake.typed_answer)
  * [fake\_field](#wizard_ui_bridge._fake.fake_field)
* [wizard\_ui\_bridge.\_table\_matrix](#wizard_ui_bridge._table_matrix)
  * [TableMatrix](#wizard_ui_bridge._table_matrix.TableMatrix)
    * [\_\_init\_\_](#wizard_ui_bridge._table_matrix.TableMatrix.__init__)
    * [request](#wizard_ui_bridge._table_matrix.TableMatrix.request)
    * [values](#wizard_ui_bridge._table_matrix.TableMatrix.values)
    * [cell\_name](#wizard_ui_bridge._table_matrix.TableMatrix.cell_name)
    * [\_dimensions](#wizard_ui_bridge._table_matrix.TableMatrix._dimensions)
    * [\_value](#wizard_ui_bridge._table_matrix.TableMatrix._value)
    * [\_validate](#wizard_ui_bridge._table_matrix.TableMatrix._validate)
    * [\_check\_order](#wizard_ui_bridge._table_matrix.TableMatrix._check_order)
    * [\_message](#wizard_ui_bridge._table_matrix.TableMatrix._message)
  * [\_starting\_row](#wizard_ui_bridge._table_matrix._starting_row)
  * [\_input\_cell](#wizard_ui_bridge._table_matrix._input_cell)
* [wizard\_ui\_bridge.\_textual\_widgets](#wizard_ui_bridge._textual_widgets)
  * [\_header\_widgets](#wizard_ui_bridge._textual_widgets._header_widgets)
  * [plain\_tooltip](#wizard_ui_bridge._textual_widgets.plain_tooltip)
  * [\_default\_index](#wizard_ui_bridge._textual_widgets._default_index)
  * [\_preselected](#wizard_ui_bridge._textual_widgets._preselected)
  * [\_id\_numbers](#wizard_ui_bridge._textual_widgets._id_numbers)
  * [\_field\_index](#wizard_ui_bridge._textual_widgets._field_index)
  * [\_cell\_position](#wizard_ui_bridge._textual_widgets._cell_position)
  * [\_field\_message](#wizard_ui_bridge._textual_widgets._field_message)
* [wizard\_ui\_bridge.bridge\_helpers](#wizard_ui_bridge.bridge_helpers)
  * [ERASE\_TOKEN](#wizard_ui_bridge.bridge_helpers.ERASE_TOKEN)
  * [NO\_CHOICE](#wizard_ui_bridge.bridge_helpers.NO_CHOICE)
  * [check\_text\_args](#wizard_ui_bridge.bridge_helpers.check_text_args)
  * [question\_with\_default](#wizard_ui_bridge.bridge_helpers.question_with_default)
  * [text\_answer](#wizard_ui_bridge.bridge_helpers.text_answer)
  * [path\_answer](#wizard_ui_bridge.bridge_helpers.path_answer)
  * [\_empty\_path](#wizard_ui_bridge.bridge_helpers._empty_path)
  * [\_path\_error](#wizard_ui_bridge.bridge_helpers._path_error)
  * [\_path\_exists](#wizard_ui_bridge.bridge_helpers._path_exists)
  * [\_invalid\_path](#wizard_ui_bridge.bridge_helpers._invalid_path)
  * [\_path\_must\_exist](#wizard_ui_bridge.bridge_helpers._path_must_exist)
  * [\_path\_must\_not\_exist](#wizard_ui_bridge.bridge_helpers._path_must_not_exist)
  * [\_path\_must\_be\_file](#wizard_ui_bridge.bridge_helpers._path_must_be_file)
  * [\_path\_must\_be\_dir](#wizard_ui_bridge.bridge_helpers._path_must_be_dir)
  * [\_interpret\_yes\_no](#wizard_ui_bridge.bridge_helpers._interpret_yes_no)
  * [\_yes\_no\_from\_index](#wizard_ui_bridge.bridge_helpers._yes_no_from_index)
  * [\_yes\_no\_from\_text](#wizard_ui_bridge.bridge_helpers._yes_no_from_text)
  * [ask\_yes\_no](#wizard_ui_bridge.bridge_helpers.ask_yes_no)
  * [check\_table\_rows](#wizard_ui_bridge.bridge_helpers.check_table_rows)
  * [check\_row\_bounds](#wizard_ui_bridge.bridge_helpers.check_row_bounds)
  * [run\_table](#wizard_ui_bridge.bridge_helpers.run_table)
  * [\_fill\_table](#wizard_ui_bridge.bridge_helpers._fill_table)
  * [fill\_cell](#wizard_ui_bridge.bridge_helpers.fill_cell)
  * [\_cell\_prompt](#wizard_ui_bridge.bridge_helpers._cell_prompt)
  * [cell\_checker](#wizard_ui_bridge.bridge_helpers.cell_checker)
  * [\_cell\_value](#wizard_ui_bridge.bridge_helpers._cell_value)
  * [\_kept\_value](#wizard_ui_bridge.bridge_helpers._kept_value)
  * [\_erased\_value](#wizard_ui_bridge.bridge_helpers._erased_value)
  * [\_indexed\_value](#wizard_ui_bridge.bridge_helpers._indexed_value)
  * [\_named\_value](#wizard_ui_bridge.bridge_helpers._named_value)
  * [\_choice\_result](#wizard_ui_bridge.bridge_helpers._choice_result)
  * [int\_text](#wizard_ui_bridge.bridge_helpers.int_text)
  * [out\_of\_range](#wizard_ui_bridge.bridge_helpers.out_of_range)
  * [range\_error](#wizard_ui_bridge.bridge_helpers.range_error)
  * [ask\_one](#wizard_ui_bridge.bridge_helpers.ask_one)
  * [offered\_choices](#wizard_ui_bridge.bridge_helpers.offered_choices)
  * [ask\_many](#wizard_ui_bridge.bridge_helpers.ask_many)
  * [\_resolve\_choice](#wizard_ui_bridge.bridge_helpers._resolve_choice)
  * [\_resolve\_multi](#wizard_ui_bridge.bridge_helpers._resolve_multi)
  * [\_multi\_labels](#wizard_ui_bridge.bridge_helpers._multi_labels)
  * [\_tokens\_to\_labels](#wizard_ui_bridge.bridge_helpers._tokens_to_labels)
  * [match\_token](#wizard_ui_bridge.bridge_helpers.match_token)
  * [\_best\_match](#wizard_ui_bridge.bridge_helpers._best_match)
  * [\_choice\_at\_index](#wizard_ui_bridge.bridge_helpers._choice_at_index)
  * [multi\_count\_error](#wizard_ui_bridge.bridge_helpers.multi_count_error)
  * [multi\_count\_message](#wizard_ui_bridge.bridge_helpers.multi_count_message)
  * [\_uniform](#wizard_ui_bridge.bridge_helpers._uniform)
  * [new\_row\_template](#wizard_ui_bridge.bridge_helpers.new_row_template)
  * [\_with\_start](#wizard_ui_bridge.bridge_helpers._with_start)
  * [\_is\_erase](#wizard_ui_bridge.bridge_helpers._is_erase)
* [wizard\_ui\_bridge.textual\_bridge](#wizard_ui_bridge.textual_bridge)
  * [\_TextApp](#wizard_ui_bridge.textual_bridge._TextApp)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge._TextApp.__init__)
    * [compose](#wizard_ui_bridge.textual_bridge._TextApp.compose)
    * [\_entered](#wizard_ui_bridge.textual_bridge._TextApp._entered)
  * [\_PathApp](#wizard_ui_bridge.textual_bridge._PathApp)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge._PathApp.__init__)
    * [compose](#wizard_ui_bridge.textual_bridge._PathApp.compose)
    * [\_submit\_clicked](#wizard_ui_bridge.textual_bridge._PathApp._submit_clicked)
    * [\_confirm](#wizard_ui_bridge.textual_bridge._PathApp._confirm)
  * [\_ChoiceApp](#wizard_ui_bridge.textual_bridge._ChoiceApp)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge._ChoiceApp.__init__)
    * [compose](#wizard_ui_bridge.textual_bridge._ChoiceApp.compose)
    * [on\_mount](#wizard_ui_bridge.textual_bridge._ChoiceApp.on_mount)
    * [\_picked](#wizard_ui_bridge.textual_bridge._ChoiceApp._picked)
  * [\_MultiApp](#wizard_ui_bridge.textual_bridge._MultiApp)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge._MultiApp.__init__)
    * [compose](#wizard_ui_bridge.textual_bridge._MultiApp.compose)
    * [\_selections](#wizard_ui_bridge.textual_bridge._MultiApp._selections)
    * [\_clicked](#wizard_ui_bridge.textual_bridge._MultiApp._clicked)
    * [action\_submit](#wizard_ui_bridge.textual_bridge._MultiApp.action_submit)
  * [\_FormApp](#wizard_ui_bridge.textual_bridge._FormApp)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge._FormApp.__init__)
    * [compose](#wizard_ui_bridge.textual_bridge._FormApp.compose)
    * [\_field\_widgets](#wizard_ui_bridge.textual_bridge._FormApp._field_widgets)
    * [on\_mount](#wizard_ui_bridge.textual_bridge._FormApp.on_mount)
    * [\_input\_changed](#wizard_ui_bridge.textual_bridge._FormApp._input_changed)
    * [\_input\_blurred](#wizard_ui_bridge.textual_bridge._FormApp._input_blurred)
    * [\_select\_changed](#wizard_ui_bridge.textual_bridge._FormApp._select_changed)
    * [\_checkbox\_changed](#wizard_ui_bridge.textual_bridge._FormApp._checkbox_changed)
    * [\_multi\_changed](#wizard_ui_bridge.textual_bridge._FormApp._multi_changed)
    * [\_changed](#wizard_ui_bridge.textual_bridge._FormApp._changed)
    * [\_validate](#wizard_ui_bridge.textual_bridge._FormApp._validate)
    * [\_show\_live](#wizard_ui_bridge.textual_bridge._FormApp._show_live)
    * [\_apply\_disabled](#wizard_ui_bridge.textual_bridge._FormApp._apply_disabled)
    * [\_submit\_clicked](#wizard_ui_bridge.textual_bridge._FormApp._submit_clicked)
    * [\_dialog\_clicked](#wizard_ui_bridge.textual_bridge._FormApp._dialog_clicked)
    * [action\_submit](#wizard_ui_bridge.textual_bridge._FormApp.action_submit)
    * [answers](#wizard_ui_bridge.textual_bridge._FormApp.answers)
    * [\_first\_error](#wizard_ui_bridge.textual_bridge._FormApp._first_error)
    * [\_report](#wizard_ui_bridge.textual_bridge._FormApp._report)
    * [\_set\_status](#wizard_ui_bridge.textual_bridge._FormApp._set_status)
    * [\_read\_field](#wizard_ui_bridge.textual_bridge._FormApp._read_field)
  * [WizardUiBridgeTextual](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual)
    * [\_\_init\_\_](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.__init__)
    * [ask\_text](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_text)
    * [ask\_path](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_path)
    * [ask\_yes\_no](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_yes_no)
    * [ask\_choice](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_choice)
    * [ask\_multi](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_multi)
    * [ask\_form](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_form)
    * [ask\_matrix\_form](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_matrix_form)
    * [supports\_form\_field](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.supports_form_field)
    * [\_run](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._run)
    * [\_launch](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._launch)
    * [\_collect](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._collect)
    * [\_drain\_messages](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._drain_messages)
    * [error\_file](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.error_file)
    * [show](#wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.show)
  * [\_choice\_start](#wizard_ui_bridge.textual_bridge._choice_start)
* [wizard\_ui\_bridge.\_textual\_cell](#wizard_ui_bridge._textual_cell)
  * [CellInput](#wizard_ui_bridge._textual_cell.CellInput)
    * [\_\_init\_\_](#wizard_ui_bridge._textual_cell.CellInput.__init__)
    * [value](#wizard_ui_bridge._textual_cell.CellInput.value)
    * [answer](#wizard_ui_bridge._textual_cell.CellInput.answer)
    * [error](#wizard_ui_bridge._textual_cell.CellInput.error)
    * [settle](#wizard_ui_bridge._textual_cell.CellInput.settle)
    * [take\_change](#wizard_ui_bridge._textual_cell.CellInput.take_change)
    * [\_content](#wizard_ui_bridge._textual_cell.CellInput._content)
    * [write](#wizard_ui_bridge._textual_cell.CellInput.write)
    * [tidy](#wizard_ui_bridge._textual_cell.CellInput.tidy)
    * [set\_enabled](#wizard_ui_bridge._textual_cell.CellInput.set_enabled)
    * [wants\_calendar](#wizard_ui_bridge._textual_cell.CellInput.wants_calendar)
    * [open\_dialog](#wizard_ui_bridge._textual_cell.CellInput.open_dialog)
    * [\_text](#wizard_ui_bridge._textual_cell.CellInput._text)
    * [\_path\_picked](#wizard_ui_bridge._textual_cell.CellInput._path_picked)
    * [\_date\_picked](#wizard_ui_bridge._textual_cell.CellInput._date_picked)
  * [build\_input](#wizard_ui_bridge._textual_cell.build_input)
  * [\_main\_widget](#wizard_ui_bridge._textual_cell._main_widget)
  * [\_start\_text](#wizard_ui_bridge._textual_cell._start_text)
  * [\_optional\_text](#wizard_ui_bridge._textual_cell._optional_text)
  * [\_choice\_select](#wizard_ui_bridge._textual_cell._choice_select)
  * [\_multi\_selection](#wizard_ui_bridge._textual_cell._multi_selection)
  * [\_button\_for](#wizard_ui_bridge._textual_cell._button_for)
  * [\_apply\_width](#wizard_ui_bridge._textual_cell._apply_width)
  * [\_text\_value](#wizard_ui_bridge._textual_cell._text_value)
  * [\_picked\_value](#wizard_ui_bridge._textual_cell._picked_value)
  * [\_text\_error](#wizard_ui_bridge._textual_cell._text_error)
  * [\_set\_multi](#wizard_ui_bridge._textual_cell._set_multi)

<a id="wizard_ui_bridge"></a>

# wizard\_ui\_bridge

Public API for the wizard user interface bridge.

A wizard asks a user a series of questions. WizardUiBridge is the
user-interface-independent way to ask them, so that one wizard can run
on a plain console, on a full-screen Textual user interface, or on any
other bridge an application implements.

The Textual bridge needs the optional textual package, installed with
the extra `wizard-ui-bridge[textual]`. Textual is imported only when
the Textual bridge is actually used, so importing this package, or
asking for WizardUiBridgeConsole, never imports Textual. Asking for
WizardUiBridgeTextual without textual installed raises ImportError
naming the extra to install.

Helpers for implementing a bridge of your own are in the modules
wizard_ui_bridge.bridge_helpers, wizard_ui_bridge.form_helpers and
wizard_ui_bridge.matrix_helpers. How a duration is written, read back
and shown is in the module wizard_ui_bridge.duration_style.

The modules wizard_ui_bridge.parse and wizard_ui_bridge.calendar_helpers
hold the text parsing and calendar logic shared by the bridges living in
the same repository as this package. They come with no backward
compatibility guarantees: their API can change in breaking ways without
notice.

<a id="wizard_ui_bridge.__getattr__"></a>

#### \_\_getattr\_\_

```python
def __getattr__(name: str) -> object
```

Return the Textual bridge class, imported on first use.

Textual is an optional dependency, so the Textual bridge is not
imported when this package is imported. Asking for it without
textual installed raises ImportError naming the extra to install.

<a id="wizard_ui_bridge._path"></a>

# wizard\_ui\_bridge.\_path

Reusable path-input machinery for the Textual wizard bridge.

The directory tree, the editable path input and the logic that fills
the input from a tree selection are shared between the standalone path
question and the directory picker opened from a form path field or a
matrix path cell. This module holds that shared machinery: the path
helpers, the _PathPick mixin that any host screen uses, and the
_PickerScreen modal that a form or matrix opens for one path input.

<a id="wizard_ui_bridge._path._start_dir"></a>

#### \_start\_dir

```python
def _start_dir(default: Optional[Path]) -> Path
```

Return the directory tree root for a path question.

<a id="wizard_ui_bridge._path._start_value"></a>

#### \_start\_value

```python
def _start_value(value: Optional[str], default: Optional[Path]) -> str
```

Return the initial path input text.

<a id="wizard_ui_bridge._path._new_child_prefix"></a>

#### \_new\_child\_prefix

```python
def _new_child_prefix(path: Path) -> str
```

Return path text ready for appending a child name.

<a id="wizard_ui_bridge._path._selection_text"></a>

#### \_selection\_text

```python
def _selection_text(path: Path, is_dir: bool, kind: WizardPathKind) -> str
```

Return the input text to use for a selected path.

<a id="wizard_ui_bridge._path._seed_path"></a>

#### \_seed\_path

```python
def _seed_path(value: str, default: Optional[Path]) -> Optional[Path]
```

Return the path whose folder roots the picker's tree.

<a id="wizard_ui_bridge._path._PathPick"></a>

## \_PathPick Objects

```python
class _PathPick(MessagePump)
```

Fill a path input from a directory-tree selection.

A host lays out the tree and input with pick_widgets(), keeps the
wanted WizardPathKind in _kind, and implements _confirm() to consume
the confirmed path text. Selecting in the tree fills the input;
Return in the input or the submit action confirms the current text.
It derives from MessagePump so that its @on handlers register when it
is mixed into a host screen or app.

<a id="wizard_ui_bridge._path._PathPick.pick_widgets"></a>

#### pick\_widgets

```python
def pick_widgets(start: Path, value: str) -> Iterator[Widget]
```

Yield the directory tree and the editable path input.

<a id="wizard_ui_bridge._path._PathPick._file_selected"></a>

#### \_file\_selected

```python
@on(DirectoryTree.FileSelected)
def _file_selected(event: DirectoryTree.FileSelected) -> None
```

Use the selected file as the editable input value.

<a id="wizard_ui_bridge._path._PathPick._dir_selected"></a>

#### \_dir\_selected

```python
@on(DirectoryTree.DirectorySelected)
def _dir_selected(event: DirectoryTree.DirectorySelected) -> None
```

Use the selected directory as value or editable prefix.

<a id="wizard_ui_bridge._path._PathPick._input_entered"></a>

#### \_input\_entered

```python
@on(Input.Submitted, f'#{_PATH_INPUT_ID}')
def _input_entered(event: Input.Submitted) -> None
```

Confirm the entered path when Return is pressed.

<a id="wizard_ui_bridge._path._PathPick.action_submit"></a>

#### action\_submit

```python
def action_submit() -> None
```

Confirm the current editable path input.

<a id="wizard_ui_bridge._path._PathPick._fill_input"></a>

#### \_fill\_input

```python
def _fill_input(path: Path, is_dir: bool) -> None
```

Set the input from a tree selection and move focus there.

<a id="wizard_ui_bridge._path._PathPick._confirm"></a>

#### \_confirm

```python
def _confirm(value: str) -> None
```

Consume the confirmed path text; overridden by the host.

<a id="wizard_ui_bridge._path._PickerScreen"></a>

## \_PickerScreen Objects

```python
class _PickerScreen(_PathPick, ModalScreen[Optional[str]])
```

Modal directory picker that fills a form or matrix path input.

It shows a directory tree and an editable path input, like the
standalone path question. Selecting in the tree fills the input;
Submit or Return returns the text to the form or matrix, while Cancel
or Escape returns nothing so the input keeps its current value.

<a id="wizard_ui_bridge._path._PickerScreen.__init__"></a>

#### \_\_init\_\_

```python
def __init__(options: PathAskOptions, value: str) -> None
```

Store the path kind and the tree root and initial input.

<a id="wizard_ui_bridge._path._PickerScreen.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the tree, the path input and the buttons.

<a id="wizard_ui_bridge._path._PickerScreen._submit_clicked"></a>

#### \_submit\_clicked

```python
@on(Button.Pressed, '#submit')
def _submit_clicked(event: Button.Pressed) -> None
```

Submit the picked path when the submit button is pressed.

The press is stopped here, so the host form or matrix behind the
picker does not take it for its own submit button.

<a id="wizard_ui_bridge._path._PickerScreen._cancel_clicked"></a>

#### \_cancel\_clicked

```python
@on(Button.Pressed, '#cancel')
def _cancel_clicked(event: Button.Pressed) -> None
```

Close without changing the field when cancel is pressed.

<a id="wizard_ui_bridge._path._PickerScreen.action_cancel"></a>

#### action\_cancel

```python
def action_cancel() -> None
```

Close the picker without returning a path.

<a id="wizard_ui_bridge._path._PickerScreen._confirm"></a>

#### \_confirm

```python
def _confirm(value: str) -> None
```

Return the confirmed path text to the form or matrix.

<a id="wizard_ui_bridge._ask_cell"></a>

# wizard\_ui\_bridge.\_ask\_cell

Ask one form field or matrix cell with the typed ask methods.

The base WizardUiBridge.ask_form() and ask_matrix_form() both ask one
question at a time. Every Ask*Field derives from its Ask*Cell, so a
single function asks either, given the question to show, through the
public typed ask methods of the bridge, which a derived bridge may
override. The help text of the cell is passed as help_text, so a console
user can ask to see it, and its start value as start_value. A typed
cell, such as a date, is asked as text by ask_typed(), which re-asks
until the text parses within its bounds, see wizard_ui_bridge.parse.

<a id="wizard_ui_bridge._ask_cell.ask_cell_value"></a>

#### ask\_cell\_value

```python
def ask_cell_value(bridge: 'WizardUiBridge', question: str,
                   cell: AskCell) -> Optional[PrefillValueType]
```

Ask the value of an input cell or form field and return it.

The value has the answer type of the cell (see PrefillValueType), or
is None for an empty nullable answer. A label cell has no value and
must not be passed. A typed cell is asked as text and re-asked until
the text parses within its bounds.

<a id="wizard_ui_bridge._ask_cell._AskText"></a>

## \_AskText Objects

```python
class _AskText(Protocol)
```

The bridge ask_text() signature the typed re-ask loop calls.

<a id="wizard_ui_bridge._ask_cell._AskText.__call__"></a>

#### \_\_call\_\_

```python
def __call__(question: str,
             re_ask_reason: Optional[str] = ...,
             nullable: bool = ...,
             *,
             default: Optional[str] = ...,
             start_value: Optional[str] = ...,
             help_text: Optional[str] = ...) -> Optional[str]
```

Ask for free text and return it, or None for an empty answer.

<a id="wizard_ui_bridge._ask_cell.ask_typed"></a>

#### ask\_typed

```python
def ask_typed(ask_text: _AskText, question: str,
              field: AskCell) -> Optional[PrefillValueType]
```

Re-ask a typed field or cell through ask_text until it is usable.

The format hint is shown after the question, so a console user learns
the accepted text format, and the parse error or range error is the
reason to re-ask. An empty answer yields the field default, or None
when the field is nullable. The help text of the field is passed to
ask_text as help_text, and its start value, formatted as text, as
start_value.

<a id="wizard_ui_bridge._ask_cell._ask_basic_value"></a>

#### \_ask\_basic\_value

```python
def _ask_basic_value(bridge: 'WizardUiBridge', question: str,
                     cell: AskCell) -> Optional[PrefillValueType]
```

Ask one of the original cell kinds with its typed ask method.

<a id="wizard_ui_bridge._ask_cell._ask_text_value"></a>

#### \_ask\_text\_value

```python
def _ask_text_value(bridge: 'WizardUiBridge', question: str,
                    cell: AskTextCell) -> Optional[str]
```

Ask a text cell with ask_text, starting with its start value.

<a id="wizard_ui_bridge._ask_cell._ask_int_value"></a>

#### \_ask\_int\_value

```python
def _ask_int_value(bridge: 'WizardUiBridge', question: str,
                   cell: AskIntCell) -> Optional[int]
```

Ask an integer cell with ask_int, starting with its start value.

<a id="wizard_ui_bridge._ask_cell._ask_yes_no_value"></a>

#### \_ask\_yes\_no\_value

```python
def _ask_yes_no_value(bridge: 'WizardUiBridge', question: str,
                      cell: AskYesNoCell) -> bool
```

Ask a yes/no cell with ask_yes_no, starting with its start value.

<a id="wizard_ui_bridge._ask_cell._ask_choice_value"></a>

#### \_ask\_choice\_value

```python
def _ask_choice_value(bridge: 'WizardUiBridge', question: str,
                      cell: AskChoiceCell) -> Optional[str]
```

Ask a choice, passing nullable only when it is set.

A bridge whose ask_choice() predates the nullable parameter still
asks a non-nullable choice this way. It asks a nullable choice as
one that is not nullable, so the user must choose, and a
DeprecationWarning names the method; with no choices at all there is
nothing to choose, and the answer is None without asking.

<a id="wizard_ui_bridge._ask_cell._warn_not_nullable"></a>

#### \_warn\_not\_nullable

```python
def _warn_not_nullable(method: Callable[..., object]) -> None
```

Warn that a nullable choice is asked as one that is not nullable.

<a id="wizard_ui_bridge._ask_cell._ask_multi_value"></a>

#### \_ask\_multi\_value

```python
def _ask_multi_value(bridge: 'WizardUiBridge', question: str,
                     cell: AskMultiChoiceCell) -> list[str]
```

Ask a multi-choice cell with ask_multi, starting with its start.

<a id="wizard_ui_bridge.form_defs"></a>

# wizard\_ui\_bridge.form\_defs

Definitions of types for wizard UI bridge forms.

Wizard UI bridge forms are used when a number of questions should preferably
be asked on a single form (in a GUI, textual or curses implementation).
For a good user experience the user should see all questions at the same time,
and the user should be able to fill in the answers in any order, and change
them before submitting the form.

In a GUI, curses or textual implementation, the form is typically displayed
in a single window, in something like a grid layout, with 2 columns and
2 - 10 rows. The left column contains the questions, and the right column
contains the input fields. Above the grid there is typically a longer question
or instruction, that explains to the user what the form is about. Below the
grid there are typically buttons for submitting the form, canceling the form,
and possibly for going back to a previous form step in a multi-step wizard.

A variant is the matrix form, described in module matrix_cell_defs. Each
Ask*Field of a form derives from the corresponding Ask*Cell of a matrix
form, adding the short question, and each Answer*Field derives from the
corresponding Answer*Cell.

This file defines the data types used to describe the questions and answers of
a form, and the validation callback function that is used to validate the
answers of a partly filled form.

<a id="wizard_ui_bridge.form_defs.value_out_of_range"></a>

#### value\_out\_of\_range

Kept for compatibility, see matrix_cell_defs.value_out_of_range.

<a id="wizard_ui_bridge.form_defs.AskFieldCommon"></a>

## AskFieldCommon Objects

```python
@dataclass
class AskFieldCommon()
```

Common attributes of a field in a form.

Each concrete field is one of the Ask*Field subclasses, so its Python
type already tells the bridge which kind of input to show. There is no
separate kind attribute to keep in sync.

Each Ask*Field derives from its Ask*Cell first and from this class
last, so the constructor arguments start with short_question and
help_text. help_text is declared both here and in AskCellCommon, so
a field type derived only from this class still has it.

Every field also has the keyword-only width hint of AskCellCommon,
for instance AskTextField('Name?', None, width=20).

**Attributes**:

- `short_question` - A short question to be displayed to the user.
  In a GUI implementation this is typically displayed
  as a label in a left column next to the input field.
- `help_text` - Optional help text to be displayed to the user. Could be
  used as tooltip text in a GUI implementation, or as a
  popup message in response to a help button click
  or similar user action.

<a id="wizard_ui_bridge.form_defs.AskTextField"></a>

## AskTextField Objects

```python
@dataclass
class AskTextField(AskTextCell, AskFieldCommon)
```

A text field in a form, see AskFieldCommon and AskTextCell.

<a id="wizard_ui_bridge.form_defs.AskIntField"></a>

## AskIntField Objects

```python
@dataclass
class AskIntField(AskIntCell, AskFieldCommon)
```

An integer field in a form, see AskFieldCommon and AskIntCell.

<a id="wizard_ui_bridge.form_defs.AskPathField"></a>

## AskPathField Objects

```python
@dataclass
class AskPathField(AskPathCell, AskFieldCommon)
```

A path field in a form, see AskFieldCommon and AskPathCell.

<a id="wizard_ui_bridge.form_defs.AskYesNoField"></a>

## AskYesNoField Objects

```python
@dataclass
class AskYesNoField(AskYesNoCell, AskFieldCommon)
```

A yes/no field in a form, see AskFieldCommon and AskYesNoCell.

<a id="wizard_ui_bridge.form_defs.AskChoiceField"></a>

## AskChoiceField Objects

```python
@dataclass
class AskChoiceField(AskChoiceCell, AskFieldCommon)
```

A choice field in a form, see AskFieldCommon and AskChoiceCell.

<a id="wizard_ui_bridge.form_defs.AskMultiChoiceField"></a>

## AskMultiChoiceField Objects

```python
@dataclass
class AskMultiChoiceField(AskMultiChoiceCell, AskFieldCommon)
```

A multi-choice field in a form.

See AskFieldCommon and AskMultiChoiceCell for the attributes.

<a id="wizard_ui_bridge.form_defs.AskFloatField"></a>

## AskFloatField Objects

```python
@dataclass
class AskFloatField(AskFloatCell, AskFieldCommon)
```

A float field in a form, see AskFieldCommon and AskFloatCell.

<a id="wizard_ui_bridge.form_defs.AskDateField"></a>

## AskDateField Objects

```python
@dataclass
class AskDateField(AskDateCell, AskFieldCommon)
```

A date field in a form, see AskFieldCommon and AskDateCell.

<a id="wizard_ui_bridge.form_defs.AskTimeField"></a>

## AskTimeField Objects

```python
@dataclass
class AskTimeField(AskTimeCell, AskFieldCommon)
```

A time field in a form, see AskFieldCommon and AskTimeCell.

<a id="wizard_ui_bridge.form_defs.AskDateTimeField"></a>

## AskDateTimeField Objects

```python
@dataclass
class AskDateTimeField(AskDateTimeCell, AskFieldCommon)
```

A date-time field in a form.

See AskFieldCommon and AskDateTimeCell for the attributes.

<a id="wizard_ui_bridge.form_defs.AskDurationField"></a>

## AskDurationField Objects

```python
@dataclass
class AskDurationField(AskDurationCell, AskFieldCommon)
```

A duration field in a form, see AskFieldCommon and AskDurationCell.

<a id="wizard_ui_bridge.form_defs.ALL_ASK_FIELD_TYPES"></a>

#### ALL\_ASK\_FIELD\_TYPES

Every concrete AskField class, in the order of the AskField union.

A bridge that shows all field types checks membership against this tuple
in supports_form_field(), so a field type added later is reported as
unsupported until this tuple and the bridge are extended together.

<a id="wizard_ui_bridge.form_defs.AnswerTextField"></a>

## AnswerTextField Objects

```python
@dataclass
class AnswerTextField(AnswerTextCell)
```

An answer to a text field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerIntField"></a>

## AnswerIntField Objects

```python
@dataclass
class AnswerIntField(AnswerIntCell)
```

An answer to an integer field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerPathField"></a>

## AnswerPathField Objects

```python
@dataclass
class AnswerPathField(AnswerPathCell)
```

An answer to a path field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerYesNoField"></a>

## AnswerYesNoField Objects

```python
@dataclass
class AnswerYesNoField(AnswerYesNoCell)
```

An answer to a yes/no field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerChoiceField"></a>

## AnswerChoiceField Objects

```python
@dataclass
class AnswerChoiceField(AnswerChoiceCell)
```

An answer to a choice field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerMultiChoiceField"></a>

## AnswerMultiChoiceField Objects

```python
@dataclass
class AnswerMultiChoiceField(AnswerMultiChoiceCell)
```

An answer to a multi-choice field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerFloatField"></a>

## AnswerFloatField Objects

```python
@dataclass
class AnswerFloatField(AnswerFloatCell)
```

An answer to a float field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDateField"></a>

## AnswerDateField Objects

```python
@dataclass
class AnswerDateField(AnswerDateCell)
```

An answer to a date field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerTimeField"></a>

## AnswerTimeField Objects

```python
@dataclass
class AnswerTimeField(AnswerTimeCell)
```

An answer to a time field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDateTimeField"></a>

## AnswerDateTimeField Objects

```python
@dataclass
class AnswerDateTimeField(AnswerDateTimeCell)
```

An answer to a date-time field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.AnswerDurationField"></a>

## AnswerDurationField Objects

```python
@dataclass
class AnswerDurationField(AnswerDurationCell)
```

An answer to a duration field in a form.

**Attributes**:

- `asking` - How the question was asked, including the question text, help
  text, and other attributes of the question.

<a id="wizard_ui_bridge.form_defs.PartFormValidationResult"></a>

## PartFormValidationResult Objects

```python
class PartFormValidationResult(NamedTuple)
```

Result of validating a partly filled form.

**Attributes**:

- `is_valid` - True when the form is valid, False when it is not valid.
- `message` - A message to be displayed to the user, explaining why the
  form is not valid. Empty string when the form is valid.
- `disable_row_idxs` - A tuple of row indexes that should be disabled in the
  form, because what has been filled in so far makes
  these rows irrelevant. For example if output format
  is set to some binary format, then the row(s) that
  ask for character encoding can be disabled, because
  they are irrelevant for the chosen output format.
  Actually disabling these rows is not strictly
  necessary, but it is a good user experience to do so.
  A disabled row is still submitted with its latest
  value, or with None (even when not nullable) or an
  earlier value when its input holds no valid value.
  That value is kept only to start the row with when
  the user returns to it; an application must not use
  it as a result of the wizard.
- `prefill_values` - Values the validator asks the bridge to place into
  other rows' inputs, as a tuple of (row_index, value)
  pairs. Each value must match the answer type of the
  field in that row. A bridge applies each request
  when the form is first shown and during live editing
  as if the user had typed the value; setting a value
  equal to the one already there is a no-op, so a
  validator that emits a stable value does not loop.
  The validator owns idempotency: it should emit a
  prefill only when it means to fill or overwrite the
  target. A prefill aimed at the row that just changed
  is ignored, so writing back never fights the user's
  current edit; when the form is first shown no row has
  changed, so none is ignored. A prefill aimed at a
  disabled row is still applied, so the value shows in
  the greyed
  row and takes effect if the row is later enabled. A
  row index outside the form, or a value whose type does
  not match the field, raises an exception, since both
  are validator bugs. A choice or multi-choice value not
  among the field's choices, a negative duration, and
  any prefill of a sensitive field, are ignored.
  prefill_values is a live-editing convenience only
  and is ignored when the form is submitted, so an
  application must still apply the same default on
  submit.

<a id="wizard_ui_bridge.console"></a>

# wizard\_ui\_bridge.console

Console text user interface bridge for a wizard.

This module provides the concrete console bridge used when the wizard
talks to a user through plain text streams. It recognises reserved
navigation tokens so a console user can step back, cancel the current
level or abandon the whole wizard, and the help token ':?', which shows
the help text of the question and then asks the same question again.

A question with a start value shows it as the answer an empty line
keeps, and also recognises the erase token ':e', which gives what an
empty answer gives without the start value: the default, None when
nullable, an empty string for text, and nothing selected for a
multi-choice. This is what a GUI gives when the user empties the input.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole"></a>

## WizardUiBridgeConsole Objects

```python
class WizardUiBridgeConsole(WizardUiBridge)
```

Bridge between the wizard and the console text user interface.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.__init__"></a>

#### \_\_init\_\_

```python
def __init__(stdout_file: TextIO, stdin_file: TextIO,
             stderr_file: TextIO) -> None
```

Initialize the bridge.

**Arguments**:

- `stdout_file` - Stream to print messages to.
- `stdin_file` - Stream to read user answers from.
- `stderr_file` - Stream to print errors to.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask for free text on the console; see WizardUiBridge.ask_text.

The question shows the start value, else the default, in brackets.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Show every form field type; see WizardUiBridge.

The inherited base ask_form() asks each field with the typed ask
methods, so the console form handles the typed float, date, time,
date-time and duration fields as well as the original kinds, and
a nullable choice field through ask_choice(nullable=True).

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question on the console; see ask_yes_no.

The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_table"></a>

#### ask\_table

```python
def ask_table(columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              *,
              re_ask_reason: Optional[str] = None,
              partial_check: Optional[PartialCheck] = None,
              min_rows: Optional[int] = None,
              max_rows: Optional[int] = None,
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Ask the user to fill a table on the console; see ask_table.

With both min_rows and max_rows given the table has a variable
number of rows, edited through a row-menu interface. Otherwise the
fixed rows in cells are filled one editable cell at a time. A cell
that partial_check rejects is asked again until it is accepted.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column,
  or a variable number of rows breaks
  0 <= min_rows <= len(cells) <= max_rows.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole._ask_raw"></a>

#### \_ask\_raw

```python
def _ask_raw(question: str,
             re_ask_reason: Optional[str] = None,
             choices: Optional[Sequence[str]] = None,
             *,
             help_text: Optional[str] = None) -> str | int
```

Ask one question and read a navigation-checked raw answer.

Returns the entered text, or a 0-based index into choices when
choices are offered, which is the raw-answer shape the table
helpers expect (see arg_types.AskReader).

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask one choice on the console; see WizardUiBridge.ask_choice.

A nullable choice adds the menu line '0: (none)'. Answering 0, or
giving an empty answer with no start value, then selects no
choice. The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask several choices on the console; see WizardUiBridge.ask_multi.

The start value, else the default, is marked in the menu.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole._prompt"></a>

#### \_prompt

```python
def _prompt(question: str,
            re_ask_reason: Optional[str],
            lines: Sequence[str],
            help_text: Optional[str],
            *,
            sensitive: bool = False,
            erasable: bool = False) -> str
```

Ask one question until the answer is not a request for help.

The help token shows the help text, or a note that there is none,
and asks the same question again, with the same re-ask reason. A
navigation token raises its navigation request. An erasable
question, one with a start value, lists the erase token too. An
answer of only whitespace, invisible on a console, is an empty
answer; a sensitive answer is kept exactly as typed.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole._emit_question"></a>

#### \_emit\_question

```python
def _emit_question(question: str, re_ask_reason: Optional[str],
                   lines: Sequence[str], hint: str) -> None
```

Print one question, any re-ask reason, choices and the prompt.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole._read_answer"></a>

#### \_read\_answer

```python
def _read_answer(question: str) -> str
```

Read one navigation-checked answer line from the input stream.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole._read_sensitive"></a>

#### \_read\_sensitive

```python
def _read_sensitive(question: str) -> str
```

Read sensitive text, avoiding echo on a real terminal.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.error_file"></a>

#### error\_file

```python
def error_file() -> TextIO
```

Return the stream used for validation diagnostics.

<a id="wizard_ui_bridge.console.WizardUiBridgeConsole.show"></a>

#### show

```python
def show(message: str) -> None
```

Show a message to the user.

This method prints the message to the console.

**Arguments**:

- `message` - The message to show the user.

<a id="wizard_ui_bridge.console._raise_for_navigation"></a>

#### \_raise\_for\_navigation

```python
def _raise_for_navigation(text: str) -> None
```

Raise a navigation request when text is a reserved token.

<a id="wizard_ui_bridge.console._to_index"></a>

#### \_to\_index

```python
def _to_index(text: str, choices: Sequence[str]) -> str | int
```

Map a numeric menu answer to a 0-based index, else keep the text.

Text that names one of choices exactly is kept, so a choice named
like a number is chosen by its name rather than read as an index.

<a id="wizard_ui_bridge.console._single_index"></a>

#### \_single\_index

```python
def _single_index(text: str, choices: Sequence[str], nullable: bool,
                  erasable: bool) -> str | int
```

Map a single-choice answer, reading 0 as no choice when nullable.

No choice is the empty answer, or the erase token when the question
has a start value, since an empty answer then keeps the start value.

<a id="wizard_ui_bridge.console._menu_lines"></a>

#### \_menu\_lines

```python
def _menu_lines(choices: Optional[Sequence[str]],
                marked: Optional[Sequence[str]] = None,
                mark: str = _DEFAULT_MARK) -> list[str]
```

Return the numbered menu lines, adding mark to any choice in marked.

<a id="wizard_ui_bridge.console._mark"></a>

#### \_mark

```python
def _mark(start_value: object) -> str
```

Return the menu mark of the start value, else of the default.

<a id="wizard_ui_bridge.console._multi_question"></a>

#### \_multi\_question

```python
def _multi_question(question: str) -> str
```

Return the multi-choice question with an entry hint appended.

<a id="wizard_ui_bridge._start"></a>

# wizard\_ui\_bridge.\_start

Pass a start value only to the ask methods that accept it.

The typed ask methods gained a keyword-only start_value parameter after
bridges outside this package were written. The code of this package
calls them through start_args(). For a method that does not accept
start_value yet, the start value is passed as the default instead, and
the question is not nullable. A DeprecationWarning names the method.
The question then still starts with the value, but an emptied answer
gives the start value and never None, as before start_value existed.

<a id="wizard_ui_bridge._start.StartKwargs"></a>

## StartKwargs Objects

```python
class StartKwargs(TypedDict, Generic[_V])
```

The keyword arguments that carry a start value to an ask method.

<a id="wizard_ui_bridge._start.StartArgs"></a>

## StartArgs Objects

```python
class StartArgs(NamedTuple, Generic[_V, _D])
```

The default, nullable and start keyword arguments for a method.

<a id="wizard_ui_bridge._start.start_args"></a>

#### start\_args

```python
def start_args(method: Callable[..., object],
               start_value: Optional[_V],
               default: _D,
               nullable: bool = False) -> StartArgs[_V, _D]
```

Return how to pass default, nullable and start_value to method.

With no start value, default and nullable are passed unchanged. A
method that takes start_value, by name or as **kwargs, also gets
the start value. Any other method gets the start value as its
default and nullable False, and a DeprecationWarning names it.

<a id="wizard_ui_bridge.matrix_helpers"></a>

# wizard\_ui\_bridge.matrix\_helpers

Helpers shared by the bridges that show a matrix form question.

A bridge builds the cells of a matrix form from the MatrixCellSpec of the
request with cell_at(), applies the prefills of a partial validator with
valid_cell_prefills(), and names a cell in its own message with
message_name(), which uses the CellNamer of the request and falls back
to cell_name(). A bridge asking one cell at a time names it with
row_name() and column_name(). The cells of the current shape are given
to all but cell_at() and compact_width() as a grid of AskCells, one
sequence per row. A bridge showing the whole matrix sizes an input with
no width hint by compact_width(), so a matrix of many columns stays
narrow and every such bridge agrees on the widths.

<a id="wizard_ui_bridge.matrix_helpers.cell_at"></a>

#### cell\_at

```python
def cell_at(spec: MatrixCellSpec, position: CellPosition) -> AskCell
```

Return the AskCell the specification gives for a position.

A generator is called with the position. A 2D sequence gives the
cell at the position, repeating its last row below the sequence and
the last cell of a row to the right of that row, as described for
MatrixCellSpec.

**Raises**:

- `ValueError` - The sequence, or the row used, has no cells.
- `TypeError` - The specification gave no AskCell for the position.

<a id="wizard_ui_bridge.matrix_helpers._listed_cell"></a>

#### \_listed\_cell

```python
def _listed_cell(cells: Sequence[Sequence[AskCell]],
                 position: CellPosition) -> AskCell
```

Return the cell of a 2D sequence, repeating the last row or cell.

<a id="wizard_ui_bridge.matrix_helpers.valid_cell_prefills"></a>

#### valid\_cell\_prefills

```python
def valid_cell_prefills(
    cells: Sequence[Sequence[AskCell]], changed: Optional[CellPosition],
    prefill_values: PrefillCellValues
) -> Iterator[tuple[CellPosition, PrefillValueType]]
```

Yield the prefill requests a bridge should apply, validated.

cells is the grid of the current shape and changed the cell that
just changed, or None after a shape change. Each yielded (position,
value) pair is ready to place into the input of that cell. The rules
are those of PartMatrixValidationRes.prefill_values: a prefill aimed
at the changed cell is skipped; a position outside the matrix raises
IndexError, and a label cell or a value of the wrong type raises
TypeError; a choice value not among the cell's choices, a negative
duration and any prefill of a sensitive cell are dropped.

<a id="wizard_ui_bridge.matrix_helpers._input_cell"></a>

#### \_input\_cell

```python
def _input_cell(cells: Sequence[Sequence[AskCell]],
                position: CellPosition) -> AskCell
```

Return the input cell a prefill is aimed at, raising for a bug.

<a id="wizard_ui_bridge.matrix_helpers._where"></a>

#### \_where

```python
def _where(position: CellPosition) -> str
```

Return a 0-based position as text for an exception message.

<a id="wizard_ui_bridge.matrix_helpers.row_label"></a>

#### row\_label

```python
def row_label(cells: Sequence[Sequence[AskCell]],
              position: CellPosition) -> Optional[str]
```

Return the nearest label text to the left of a cell, or None.

Labels whose text is blank, such as an empty corner, are skipped.

<a id="wizard_ui_bridge.matrix_helpers.column_label"></a>

#### column\_label

```python
def column_label(cells: Sequence[Sequence[AskCell]],
                 position: CellPosition) -> Optional[str]
```

Return the nearest label text above a cell, or None.

Labels whose text is blank, such as an empty corner, are skipped.

<a id="wizard_ui_bridge.matrix_helpers._nearest_label"></a>

#### \_nearest\_label

```python
def _nearest_label(cells: Iterable[AskCell]) -> Optional[str]
```

Return the text of the first label with non-blank text, or None.

<a id="wizard_ui_bridge.matrix_helpers.cell_name"></a>

#### cell\_name

```python
def cell_name(cells: Sequence[Sequence[AskCell]],
              position: CellPosition) -> str
```

Return a name of a cell for a message shown to the user.

The name is the row label and the column label of the cell joined
with ' / ', such as 'Bob / Tue'. Where a label is missing, the 1-based
row or column number takes its place, such as 'Row 2 / Start date'.

<a id="wizard_ui_bridge.matrix_helpers.row_name"></a>

#### row\_name

```python
def row_name(cells: Sequence[Sequence[AskCell]],
             position: CellPosition) -> str
```

Return the row label of a cell, or its 1-based row as 'Row 2'.

<a id="wizard_ui_bridge.matrix_helpers.column_name"></a>

#### column\_name

```python
def column_name(cells: Sequence[Sequence[AskCell]],
                position: CellPosition) -> str
```

Return the column label of a cell, or 'Column 3' when it has none.

<a id="wizard_ui_bridge.matrix_helpers.message_name"></a>

#### message\_name

```python
def message_name(namer: Optional[CellNamer], answers: AnswerCells,
                 cells: Sequence[Sequence[AskCell]],
                 position: CellPosition) -> str
```

Return the name of a cell for a message the bridge writes itself.

The CellNamer of the request names the cell when it is given and
returns a non-empty name; otherwise cell_name() does.

<a id="wizard_ui_bridge.matrix_helpers.compact_width"></a>

#### compact\_width

```python
def compact_width(cell: AskCell) -> Optional[int]
```

Return the default text width of a matrix input, in characters.

This is the width of the text part of the input of a cell that has
no width hint, narrower than a form row, since a matrix shows many
inputs side by side. A typed input fits a typical value rather than
its format hint, and a choice or multi-choice input fits its longest
choice. A yes/no check box has no text part and a label no input, so
both give None.

<a id="wizard_ui_bridge._help"></a>

# wizard\_ui\_bridge.\_help

Pass a help text only to the ask methods and readers that accept it.

The typed ask methods, ask_table() and the AskReader of the table helpers
gained a keyword-only help_text parameter after bridges outside this
package were written. The code of this package calls the typed ask
methods and the readers through help_kwargs(), which leaves the help
text out, with a DeprecationWarning, for a method or reader that does
not accept it yet, so an older bridge keeps working until it is updated.

<a id="wizard_ui_bridge._help.HelpKwargs"></a>

## HelpKwargs Objects

```python
class HelpKwargs(TypedDict)
```

The keyword arguments that carry a help text to an ask method.

<a id="wizard_ui_bridge._help.help_kwargs"></a>

#### help\_kwargs

```python
def help_kwargs(method: Callable[..., object],
                help_text: Optional[str]) -> HelpKwargs
```

Return help_text as keyword arguments for method, if it takes them.

A method that takes neither a help_text parameter nor **kwargs gets
no keyword arguments, and a DeprecationWarning names the method.

<a id="wizard_ui_bridge._help.warn_deprecated"></a>

#### warn\_deprecated

```python
def warn_deprecated(message: str) -> None
```

Warn of a deprecated use, naming the caller outside this package.

The warning is attributed to the first line of code outside this
package on the way here, such as the wizard's call, not to a line of
this package, so the caller's warning filters apply to it.

<a id="wizard_ui_bridge._help.accepts_keyword"></a>

#### accepts\_keyword

```python
def accepts_keyword(method: Callable[..., object], name: str) -> bool
```

Return whether method takes the keyword name, or any **kwargs.

A positional-only parameter of that name cannot be given by keyword.

<a id="wizard_ui_bridge.matrix_cell_defs"></a>

# wizard\_ui\_bridge.matrix\_cell\_defs

Definitions of cell types for wizard UI bridge matrix forms.

A matrix form asks a single context setting question on the top of the
screen, followed by a matrix of cells. Each cell typically represents a
single input field for a validated input. However, a cell may also be a
label that is only text displayed with no input. Typically the label cells
are used to name the rows and columns of the matrix, but they are not
limited to the edges; they can appear anywhere in the grid to provide
context or labels for the input cells. The matrix form also has a
feed-back area, typically below the grid, where validation messages or
other contextual information can be displayed to the user.

One example of a matrix form is a list of contractors, one contractor
per row in the matrix, with a column containing the name,
another column the start date as date picker, yet another column the
end date as date picker, the last column the file name of the contract
as file picker.

An Ask*Cell is like the corresponding Ask*Field of a form, except that
no question is asked per cell. Each Ask*Field derives from its Ask*Cell,
so code written for a cell also handles the corresponding form field.
Likewise each Answer*Field derives from its Answer*Cell.

The request, dimensions and validator of a matrix form are defined in
module matrix_defs.

Start value: every input cell, and every form field, can start with a
value of its own, separate from its default. The default is what an
empty answer gives; the keyword-only start_value is only where the input
starts, and the user may keep it, change it or empty it. An input starts
with its start_value when that is not None, else with its default (see
the start_or_default property of each cell). Emptying the input gives
what an empty answer gives without a start value: the default, None
when nullable, an empty string for text, nothing selected for a
multi-choice, and otherwise an answer that is not yet valid. So unlike
a default, a start_value may be combined with nullable. A start_value
follows the same rules as a default: a choice, within the bounds, and
not allowed on sensitive text. A path cell holds it in its
PathAskOptions. A console bridge shows the start value as the answer
Enter keeps and offers ':e' to empty the input.

<a id="wizard_ui_bridge.matrix_cell_defs._OrderedValue"></a>

## \_OrderedValue Objects

```python
class _OrderedValue(Protocol)
```

A value comparable to values of its own type with < and >.

Int, float, date, time, datetime and timedelta all satisfy this, so a
single helper can range-check every ordered cell. The other operand
is Any because each concrete type only compares with itself, which is
exactly how the standard library types are annotated.

<a id="wizard_ui_bridge.matrix_cell_defs._OrderedValue.__lt__"></a>

#### \_\_lt\_\_

```python
def __lt__(other: Any) -> bool
```

Return whether this value sorts before other.

<a id="wizard_ui_bridge.matrix_cell_defs._OrderedValue.__gt__"></a>

#### \_\_gt\_\_

```python
def __gt__(other: Any) -> bool
```

Return whether this value sorts after other.

<a id="wizard_ui_bridge.matrix_cell_defs.value_out_of_range"></a>

#### value\_out\_of\_range

```python
def value_out_of_range(value: _OrderedT, minimum: Optional[_OrderedT],
                       maximum: Optional[_OrderedT]) -> bool
```

Return whether value lies outside the inclusive bounds.

<a id="wizard_ui_bridge.matrix_cell_defs.has_time_zone"></a>

#### has\_time\_zone

```python
def has_time_zone(value: object) -> bool
```

Return whether value is a time or date-time with a time zone.

Python cannot compare such a value with one without a time zone.

<a id="wizard_ui_bridge.matrix_cell_defs.check_bounds"></a>

#### check\_bounds

```python
def check_bounds(minimum: Optional[_OrderedValue],
                 maximum: Optional[_OrderedValue],
                 default: Optional[_OrderedValue],
                 start_value: Optional[_OrderedValue] = None) -> None
```

Raise ValueError when ordered bounds, default or start disagree.

Each given value must also be one a user can type back: a float must
be finite and a duration must not be negative. Times and date-times
must all have a time zone or all have none, so that they compare.

<a id="wizard_ui_bridge.matrix_cell_defs._check_typable"></a>

#### \_check\_typable

```python
def _check_typable(value: _OrderedValue) -> None
```

Raise ValueError for a float or duration a user cannot type.

<a id="wizard_ui_bridge.matrix_cell_defs.AskCellCommon"></a>

## AskCellCommon Objects

```python
@dataclass
class AskCellCommon()
```

Common attributes of a cell in a matrix form.

Each concrete cell is one of the Ask*Cell subclasses, so its Python
type already tells the bridge which kind of input to show.

**Attributes**:

- `help_text` - Optional help text to be displayed to the user. Could be
  used as tooltip text in a GUI implementation, or as a
  popup message in response to a help button click
  or similar user action.
- `width` - Optional hint for the width of the cell's input, in
  characters, or None to let the bridge choose. It is only a
  hint, and the shown width is approximate, depending on the
  fonts and widgets of the UI; a UI may also ignore it, as a
  console does. It sizes the text part of an input, not a
  button beside it such as Browse or Pick, and the list of a
  multi-choice cell. On a label cell it is the width at which
  the text wraps. A yes/no check box has no text part, so it
  ignores the hint. It is keyword-only, and must be an int of
  at least 1: any other type, a bool included, raises
  TypeError, and a smaller int raises ValueError.

<a id="wizard_ui_bridge.matrix_cell_defs.AskCellCommon.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that a width hint is a whole number of characters.

<a id="wizard_ui_bridge.matrix_cell_defs.AskLabelCell"></a>

## AskLabelCell Objects

```python
@dataclass
class AskLabelCell(AskCellCommon)
```

A label cell in a matrix form, only text with no input.

A label cell typically names a row or a column of the matrix, but it
can be placed anywhere in the grid. It gives no answer, so its
position in the answers of a matrix form holds None.

Help text is seldom needed on a label, so unlike the input cells a
label cell defaults help_text to None. It is keyword-only, so the
text comes first: AskLabelCell('Name') or
AskLabelCell('Name', help_text='...').

**Attributes**:

- `text` - The text displayed in the cell.
- `help_text` - Optional help text, as for any cell; None by default.
- `bold` - A hint to show the text in bold, for instance to make a
  header stand out. A UI that cannot show bold text ignores
  it, so the look is not guaranteed. Keyword-only.
- `italic` - A hint to show the text in italics, ignored like bold by
  a UI that cannot show it. Keyword-only.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTextCell"></a>

## AskTextCell Objects

```python
@dataclass
class AskTextCell(AskCellCommon)
```

A text cell in a matrix form.

**Attributes**:

- `nullable` - When True an empty answer is reported as None. When
  False an empty answer with no default is the empty
  string. Not allowed together with a default, which
  raises ValueError.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it.
- `sensitive` - True when the bridge must avoid echoing the entered text,
  such as for passwords. Neither a default nor a
  start_value is allowed for a sensitive question.
- `start_value` - The text the input starts with, or None to start
  with the default. Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTextCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that the text cell arguments are valid.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTextCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[str]
```

Return the text the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell"></a>

## AskRangeCell Objects

```python
@dataclass
class AskRangeCell(AskCellCommon, Generic[_OrderedT])
```

A cell in a matrix form for an ordered value with optional bounds.

This is the common base of the integer, float, date, time, date-time
and duration cells, so a bridge can handle their shared attributes
once.

**Attributes**:

- `nullable` - When True an empty answer is reported as None. When
  False an empty answer with no default will be re-asked
  until the user fills in a valid value. Not allowed
  together with a default, which raises ValueError.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it.
- `min_value` - The minimum allowed value, or None for no minimum.
  The min value is inclusive.
- `max_value` - The maximum allowed value, or None for no maximum.
  The max value is inclusive.
- `start_value` - The value the input starts with, or None to start
  with the default. It must lie within the bounds.
  Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that the bounds, the default, the start and nullable agree.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[_OrderedT]
```

Return the value the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell._check_kind"></a>

#### \_check\_kind

```python
def _check_kind() -> None
```

Raise ValueError for a value of the wrong kind for the cell.

It runs before the values are compared. Every value of the right
Python type is of the right kind here; a date cell narrows that.

<a id="wizard_ui_bridge.matrix_cell_defs.AskRangeCell.given_values"></a>

#### given\_values

```python
def given_values() -> list[_OrderedT]
```

Return the start, default and bounds, in that order, if given.

<a id="wizard_ui_bridge.matrix_cell_defs.AskIntCell"></a>

## AskIntCell Objects

```python
@dataclass
class AskIntCell(AskRangeCell[int])
```

An integer cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskPathCell"></a>

## AskPathCell Objects

```python
@dataclass
class AskPathCell(AskCellCommon)
```

A path cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a file/directory chooser dialog.

**Attributes**:

- `path_options` - Options for how the path question is asked, including
  whether the path must exist, whether it must be a file
  or a directory, and its default and start_value.

<a id="wizard_ui_bridge.matrix_cell_defs.AskYesNoCell"></a>

## AskYesNoCell Objects

```python
@dataclass
class AskYesNoCell(AskCellCommon)
```

A yes/no cell in a matrix form.

In a GUI implementation this is typically displayed as a checkbox or a
toggle button.

**Attributes**:

- `default` - The boolean value used when the user makes no explicit
  choice. In a GUI implementation this is typically shown as
  the starting value in the checkbox or toggle, unless a
  start_value is given, and the user can change it.
- `start_value` - The value the check box or toggle starts with, or
  None to start with the default. Keyword-only. See
  Start value in the module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskYesNoCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> bool
```

Return the value the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskChoiceCell"></a>

## AskChoiceCell Objects

```python
@dataclass
class AskChoiceCell(AskCellCommon)
```

A choice cell in a matrix form.

In a GUI implementation this is typically displayed as a dropdown list
or a set of radio buttons.

**Attributes**:

- `choices` - The allowed choices for the answer.
- `default` - The value returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it. It must
  be one of choices, or ValueError is raised.
- `nullable` - When True the user may leave the choice empty, which is
  reported as None. When False an empty choice with no
  default is not a valid final answer. Not allowed
  together with a default, which raises ValueError.
- `start_value` - The choice the input starts with, or None to start
  with the default. It must be one of choices.
  Keyword-only. See Start value in the
  module docstring.

<a id="wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that default and start are choices, default not nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AskChoiceCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[str]
```

Return the choice the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell"></a>

## AskMultiChoiceCell Objects

```python
@dataclass
class AskMultiChoiceCell(AskCellCommon)
```

A multi-choice cell in a matrix form.

In a GUI implementation this is typically displayed as a list of checkboxes
or a list of items with multiple selection enabled.

**Attributes**:

- `choices` - The allowed choices for the answer.
- `default` - The values returned when user fills in nothing, or None for
  no default. In a GUI implementation this is typically shown
  as the starting value in the input field, unless a
  start_value is given, and the user can change it. It must
  name distinct choices, at most max_select of them, but may
  name fewer than min_select.
- `min_select` - The minimum number of choices that must be selected.
- `max_select` - The maximum number of choices that can be selected,
  or None for no maximum. The bounds must satisfy
  0 <= min_select <= max_select <= len(choices).
- `start_value` - The choices the input starts with, or None to start
  with the default. It follows the rules of a default.
  Emptying the selection selects nothing, not the
  default. Keyword-only. See Start value in the
  module docstring.
  
  A default, start_value or bounds breaking these rules raise ValueError.

<a id="wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that the bounds, the default and the start fit the choices.

<a id="wizard_ui_bridge.matrix_cell_defs.AskMultiChoiceCell.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[Sequence[str]]
```

Return the choices the input starts with: start_value or default.

<a id="wizard_ui_bridge.matrix_cell_defs.AskFloatCell"></a>

## AskFloatCell Objects

```python
@dataclass
class AskFloatCell(AskRangeCell[float])
```

A float cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateCell"></a>

## AskDateCell Objects

```python
@dataclass
class AskDateCell(AskRangeCell[date])
```

A date cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a date chooser dialog.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateCell._check_kind"></a>

#### \_check\_kind

```python
def _check_kind() -> None
```

Raise ValueError when a value has a time.

A datetime is a date to Python and to mypy, but it does not compare
with a date, so a date-time bound, default or start is refused.

<a id="wizard_ui_bridge.matrix_cell_defs.AskTimeCell"></a>

## AskTimeCell Objects

```python
@dataclass
class AskTimeCell(AskRangeCell[time])
```

A time cell in a matrix form.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell"></a>

## AskDateTimeCell Objects

```python
@dataclass
class AskDateTimeCell(AskRangeCell[datetime])
```

A date-time cell in a matrix form.

In a GUI implementation this is typically displayed as a text input field
with a button next to it that opens a date-time chooser dialog for the
date part.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDateTimeCell._check_kind"></a>

#### \_check\_kind

```python
def _check_kind() -> None
```

Raise ValueError when a value is a date without a time.

A date does not compare with a datetime, so such a bound, default
or start is refused.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDurationCell"></a>

## AskDurationCell Objects

```python
@dataclass
class AskDurationCell(AskRangeCell[timedelta])
```

A duration cell in a matrix form.

**Attributes**:

- `duration_style` - Which ways of writing the duration are accepted,
  which way values are shown in, and which ways are
  rewritten into it when the user leaves the cell,
  see wizard_ui_bridge.duration_style. The default
  style accepts every way and shows days.
  Keyword-only; any other type raises TypeError.

<a id="wizard_ui_bridge.matrix_cell_defs.AskDurationCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check the bounds as any range cell does, and the style type.

<a id="wizard_ui_bridge.matrix_cell_defs.ALL_ASK_CELL_TYPES"></a>

#### ALL\_ASK\_CELL\_TYPES

Every concrete AskCell class, in the order of the AskCell union.

A bridge that shows all cell types checks membership against this tuple,
so a cell type added later is reported as unsupported until this tuple
and the bridge are extended together. Since every Ask*Field derives from
its Ask*Cell, an isinstance check against this tuple also accepts fields.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerTextCell"></a>

## AnswerTextCell Objects

```python
@dataclass
class AnswerTextCell()
```

An answer to a text cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerIntCell"></a>

## AnswerIntCell Objects

```python
@dataclass
class AnswerIntCell()
```

An answer to an integer cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerPathCell"></a>

## AnswerPathCell Objects

```python
@dataclass
class AnswerPathCell()
```

An answer to a path cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerYesNoCell"></a>

## AnswerYesNoCell Objects

```python
@dataclass
class AnswerYesNoCell()
```

An answer to a yes/no cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerChoiceCell"></a>

## AnswerChoiceCell Objects

```python
@dataclass
class AnswerChoiceCell()
```

An answer to a choice cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The chosen value, one of the choices, or None. A final
  answer is None only when the choice is nullable and left
  empty, or when the choice is disabled by a validator because
  it is irrelevant given the current state of the form.
  Otherwise None only tells a validator that a choice
  with no default has not been answered yet: a bridge makes
  sure such a choice is answered before the form is submitted
  for final validation.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerMultiChoiceCell"></a>

## AnswerMultiChoiceCell Objects

```python
@dataclass
class AnswerMultiChoiceCell()
```

An answer to a multi-choice cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The values of the answer.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerFloatCell"></a>

## AnswerFloatCell Objects

```python
@dataclass
class AnswerFloatCell()
```

An answer to a float cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDateCell"></a>

## AnswerDateCell Objects

```python
@dataclass
class AnswerDateCell()
```

An answer to a date cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerTimeCell"></a>

## AnswerTimeCell Objects

```python
@dataclass
class AnswerTimeCell()
```

An answer to a time cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDateTimeCell"></a>

## AnswerDateTimeCell Objects

```python
@dataclass
class AnswerDateTimeCell()
```

An answer to a date-time cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.matrix_cell_defs.AnswerDurationCell"></a>

## AnswerDurationCell Objects

```python
@dataclass
class AnswerDurationCell()
```

An answer to a duration cell in a matrix form.

**Attributes**:

- `asking` - How the cell was asked, including the help text and other
  attributes of the cell.
- `value` - The value of the answer, or None when the user did not fill in
  anything and the cell is nullable.

<a id="wizard_ui_bridge.arg_types"></a>

# wizard\_ui\_bridge.arg\_types

Types used as arguments to the WizardUiBridge class.

<a id="wizard_ui_bridge.arg_types.AskReader"></a>

## AskReader Objects

```python
class AskReader(Protocol)
```

A reader of one raw user answer, used by the table helpers.

It takes a prompt, an optional re-ask reason, optional choices and a
keyword-only help text, and returns the raw user answer as text or a
0-based choice index. The shared table helpers take one, so every
bridge that fills a table one cell at a time supplies its own reader
and shares the table code. A reader without the help_text parameter
still works but is deprecated: the table helpers then leave the help
text out and issue a DeprecationWarning.

<a id="wizard_ui_bridge.arg_types.AskReader.__call__"></a>

#### \_\_call\_\_

```python
def __call__(question: str,
             re_ask_reason: Optional[str],
             choices: Optional[Sequence[str]],
             *,
             help_text: Optional[str] = None) -> str | int
```

Ask one question and return the raw answer.

**Arguments**:

- `question` - The prompt to show.
- `re_ask_reason` - The reason for re-asking, or None.
- `choices` - The choices to offer as a menu, or None for text.
- `help_text` - The help text to show when the user asks for help,
  or None when there is no help.

<a id="wizard_ui_bridge.arg_types.WizardNavigation"></a>

## WizardNavigation Objects

```python
class WizardNavigation(Exception)
```

Base class for wizard navigation requests raised by a bridge.

A user interface raises a subclass of this exception from an ask
method when the user wants to move within the wizard instead of
answering the current question. The wizard keeps these distinct from
validation errors, so its retry loops never catch them and they
reach the navigation driver unchanged.

<a id="wizard_ui_bridge.arg_types.WizardBack"></a>

## WizardBack Objects

```python
class WizardBack(WizardNavigation)
```

Request to return to the previous wizard question.

A bridge raises this when the user chooses "back". The wizard
restores the data collected before the previous question and asks
that question again. Raised at the first question of one wizard call
it has no earlier question within that call, so the wizard lets it
propagate out to the application. The application can then step back
in its own outer navigation, for instance to the previous section.

<a id="wizard_ui_bridge.arg_types.WizardCancelLevel"></a>

## WizardCancelLevel Objects

```python
class WizardCancelLevel(WizardNavigation)
```

Request to leave the current level and change what opened it.

A bridge raises this when the user asks to step out of the current
level of questions, such as a table of detail values or a group of
questions that exist only because of an earlier choice.
Unlike WizardBack, which moves to the previous question at the same
level, this asks to return to the question one level out whose answer
opened the current level, so the user can change that answer. The
answers collected at the current level are not recorded as answers,
but a well crafted wizard keeps them in memory as drafts so that
they can be offered as defaults if the user returns to the level and
provided that answers to other questions have not invalidated them.

Each level's driver catches this from the level it opened and re-asks
the opening question. When the current level has no enclosing level,
the outermost driver cannot step out; following this contract it
re-asks the current question and tells the user there is no outer
level. Nesting may be arbitrarily deep: each driver either handles the
request for the level it opened or lets it propagate further out.

<a id="wizard_ui_bridge.arg_types.WizardAbort"></a>

## WizardAbort Objects

```python
class WizardAbort(WizardNavigation)
```

Request to abandon the whole wizard.

A bridge raises this when the user gives up entirely. The wizard does
not catch it; it propagates out of the wizard call so the application
can stop the questioning session.

<a id="wizard_ui_bridge.arg_types.WizardPathKind"></a>

## WizardPathKind Objects

```python
class WizardPathKind(Enum)
```

Expected path type and existence for a path question.

<a id="wizard_ui_bridge.arg_types.check_nullable"></a>

#### check\_nullable

```python
def check_nullable(nullable: bool, has_default: bool) -> None
```

Raise ValueError when nullable is combined with a default.

A None answer means that nothing is filled in or selected, while a
default fills in a value for an empty answer, so asking for both is
a contradiction and a programming error in the calling code.

**Arguments**:

- `nullable` - Whether an empty answer is reported as None.
- `has_default` - Whether a default value is given.

**Raises**:

- `ValueError` - Both nullable and has_default are True.

<a id="wizard_ui_bridge.arg_types.check_choices"></a>

#### check\_choices

```python
def check_choices(choices: Sequence[str]) -> None
```

Raise an error unless choices is a sequence of distinct strings.

A lone string is itself a sequence of strings, so passed where a
sequence of choices belongs it would offer its characters instead.

An unordered collection, such as a set, has no order to show the
choices in and no index to answer with, so it is no sequence here.

**Raises**:

- `TypeError` - choices is a str, no sequence, or holds a non-string.
- `ValueError` - A choice is repeated, so it could not be told apart.

<a id="wizard_ui_bridge.arg_types.check_choice_args"></a>

#### check\_choice\_args

```python
def check_choice_args(choices: Sequence[str],
                      default: Optional[str],
                      nullable: bool,
                      start_value: Optional[str] = None) -> None
```

Raise an error when single-choice arguments contradict each other.

**Arguments**:

- `choices` - The choices offered.
- `default` - The choice selected by an empty answer, or None.
- `nullable` - Whether no choice is allowed, reported as None.
- `start_value` - The choice the question starts with, or None.

**Raises**:

- `TypeError` - choices is no sequence of strings, see
  check_choices().
- `ValueError` - choices repeats a choice, choices is empty while no
  choice is not allowed, default or start_value is not
  one of choices, or default is given together with
  nullable.

<a id="wizard_ui_bridge.arg_types.check_multi_args"></a>

#### check\_multi\_args

```python
def check_multi_args(choices: Sequence[str],
                     default: Optional[Sequence[str]],
                     min_select: int,
                     max_select: Optional[int],
                     start_value: Optional[Sequence[str]] = None) -> None
```

Raise ValueError when multi-choice arguments contradict each other.

The selection bounds must be satisfiable, so 0 <= min_select <=
max_select <= len(choices), where a max_select of None stands for
len(choices). A default must name distinct choices, at most
max_select of them. It may name fewer than min_select, leaving the
rest of the selection for the user to make deliberately. A
start_value follows the same rules as a default.

**Arguments**:

- `choices` - The choices offered.
- `default` - The choices pre-selected by an empty answer, or None.
- `min_select` - The smallest acceptable number of choices.
- `max_select` - The largest acceptable number of choices, or None.
- `start_value` - The choices the question starts with, or None.

**Raises**:

- `TypeError` - choices is no sequence of strings, see
  check_choices().
- `ValueError` - choices repeats a choice, the bounds cannot be
  satisfied, or default or start_value names a value
  that is not a choice, names a choice twice or names
  more than max_select choices.

<a id="wizard_ui_bridge.arg_types._check_selection"></a>

#### \_check\_selection

```python
def _check_selection(name: str, selection: Sequence[str],
                     choices: Sequence[str], upper: int) -> None
```

Raise ValueError unless selection is at most upper distinct choices.

The message names the argument, such as default or start_value.

<a id="wizard_ui_bridge.arg_types.PathAskOptions"></a>

## PathAskOptions Objects

```python
@dataclass(frozen=True)
class PathAskOptions()
```

Options for a path question.

**Attributes**:

- `kind` - The expected path type and existence.
- `nullable` - When True an empty answer is reported as None. Not
  allowed together with a default.
- `default` - The path returned by an empty answer, or None for no
  default.
- `start_value` - The path the question starts with, or None to start
  with the default. It only sets where the input
- `starts` - an answer the user empties still means what
  an empty answer means, so nullable may be combined
  with a start_value. Keyword-only.

<a id="wizard_ui_bridge.arg_types.PathAskOptions.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that nullable is not combined with a default.

<a id="wizard_ui_bridge.arg_types.PathAskOptions.start_or_default"></a>

#### start\_or\_default

```python
@property
def start_or_default() -> Optional[Path]
```

Return the path the input starts with: start_value or default.

<a id="wizard_ui_bridge.arg_types.TableColumn"></a>

## TableColumn Objects

```python
@dataclass(frozen=True)
class TableColumn()
```

Header and editability for one whole column of a table question.

A table question describes its columns once. Read-only columns show
fixed text the user cannot edit, such as a column of parameter names.
Per-cell values and value constraints are described by TableCell.

**Attributes**:

- `header` - Column heading shown to the user.
- `read_only` - True when the whole column shows fixed text the user
  cannot edit.

<a id="wizard_ui_bridge.arg_types.TableCell"></a>

## TableCell Objects

```python
@dataclass(frozen=True)
class TableCell()
```

Initial content and value constraints for one table cell.

A table question holds one TableCell per column in each row, so each
row of an editable column can offer its own finite value set. This
suits a table whose rows are different parameters that each accept
different values, such as one settings row per named option.

**Attributes**:

- `value` - The initial text shown in the cell. For a read-only column
  this is the fixed text. For an editable column it is the
  pre-filled value, or None for an empty cell.
- `choices` - The finite set of values this cell accepts, or None for
  free text. A graphical bridge can render choices as a
  drop-down.
- `nullable` - True when the user may leave the cell empty, which the
  table reports as None. False when an empty cell is not
  interpreted as None: with choices None an empty cell is
  an empty string the validation may or may not accept,
  and with choices given an empty editable cell is not yet
  a valid final value.

**Raises**:

- `TypeError` - choices is no sequence of strings, see
  check_choices().
- `ValueError` - choices is given and repeats a choice, is empty while
  the cell is not nullable, or value is neither None nor
  one of choices.

<a id="wizard_ui_bridge.arg_types.TableCell.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that the choices can be told apart and hold the value.

<a id="wizard_ui_bridge.matrix_defs"></a>

# wizard\_ui\_bridge.matrix\_defs

Definitions of the request and validator types of a matrix form.

A matrix form asks a single context setting question on the top of the
screen, followed by a matrix of cells, and has a feed-back area for
messages from a partial validator. The cell types are defined in module
matrix_cell_defs.

The number of rows and columns may vary at run time between the minimum
and maximum dimensions of the request. Rows and columns with only labels
still count like any other row or column. Rows and columns are only
appended after the last row or column, and only the last row or column
is deleted, so the position of a remaining cell never changes.

Labels can be used to provide context at any position in the matrix.
There is no requirement for any position to have a label;
labels are optional and can be placed wherever needed.

Sometimes the client chooses a design with leading label rows
or columns that provide context for the rest of the matrix.
A minimum dimension larger than the number of leading label
rows or columns keeps those labels from being deleted.

<a id="wizard_ui_bridge.matrix_defs.CellPosition"></a>

## CellPosition Objects

```python
class CellPosition(NamedTuple)
```

The position of a cell in a matrix form, both indexes 0-based.

**Attributes**:

- `row` - The row index of the cell.
- `column` - The column index of the cell.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimension"></a>

## MatrixDimension Objects

```python
@dataclass(frozen=True)
class MatrixDimension()
```

The number of rows and columns of a matrix form.

Label rows and label columns count like any other row or column.

**Attributes**:

- `rows` - The number of rows in the matrix.
- `columns` - The number of columns in the matrix.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimension.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that neither size is negative.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimensions"></a>

## MatrixDimensions Objects

```python
@dataclass(frozen=True)
class MatrixDimensions()
```

The minimum, maximum and default dimensions of a matrix form.

When min and max are equal the matrix has a fixed shape, which
MatrixDimensions.fixed(rows, columns) builds directly. Otherwise the
user may append or delete the last row or column within the bounds.
An appended row or column normally shows cells the MatrixCellSpec
already gives for its position; see MatrixCellSpec for when a cell
is repeated instead.

**Attributes**:

- `min` - The minimum dimensions of the matrix.
- `max` - The maximum dimensions of the matrix.
- `default` - The default dimensions of the matrix.
  What is first shown before the user resizes the matrix.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimensions.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that min <= default <= max for both rows and columns.

<a id="wizard_ui_bridge.matrix_defs.MatrixDimensions.fixed"></a>

#### fixed

```python
@classmethod
def fixed(cls, rows: int, columns: int) -> Self
```

Return the dimensions of a matrix the user cannot resize.

The minimum, maximum and default dimensions are all rows x columns.

<a id="wizard_ui_bridge.matrix_defs.PartMatrixValidationRes"></a>

## PartMatrixValidationRes Objects

```python
class PartMatrixValidationRes(NamedTuple)
```

Result of validating a partly filled matrix form.

**Attributes**:

- `is_valid` - True when the form is valid, False when it is not valid.
- `message` - A message to be displayed to the user, explaining why the
  form is not valid. Empty string when the form is valid.
- `disable_cells` - A tuple of positions that should be disabled in the
  matrix, because what has been filled in so far makes
  these cells irrelevant. For example if output format
  is set to some binary format, then the cell(s) that
  ask for character encoding can be disabled, because
  they are irrelevant for the chosen output format.
  Each result replaces the disabled cells of the
  previous one. Actually disabling these cells is not
  strictly necessary, but it is a good user experience
  to do so. A disabled cell is still submitted with its
  latest value, or with None (even when not nullable)
  or an earlier value when its input holds no valid
  value. That value is kept only to start the cell with
  when the user returns to it; an application must not
  use it as a result of the wizard.
- `prefill_values` - Values the validator asks the bridge to place into
  other cells' inputs, as a tuple of
  (cell_position, value) pairs. Each value must match
  the answer type of the cell in that position. A bridge
  applies each request when the matrix is first shown
  and during live editing as if the user had typed
  the value; setting a value equal to the one already
  there is a no-op, so a validator that emits a stable
  value does not loop. The validator owns idempotency:
  it should emit a prefill only when it means to fill
  or overwrite the target. A prefill aimed at the cell
  that just changed is ignored, so writing back never
  fights the user's current edit; when the matrix is
  first shown no cell has changed, so none is ignored.
  A prefill aimed at a disabled cell is still applied,
  so the value shows in the greyed cell and takes effect
  if the cell is later enabled. A cell position outside
  the matrix, a label cell, or a value whose type does
  not match the cell, raises an exception, since all
  are validator bugs. A choice or multi-choice value not
  among the cell's choices, a negative duration, and
  any prefill of a sensitive cell, are ignored.
  prefill_values is a live-editing convenience only
  and is ignored when the form is submitted, so an
  application must still apply the same default on
  submit.

<a id="wizard_ui_bridge.matrix_defs.MatrixConsoleQuestion"></a>

## MatrixConsoleQuestion Objects

```python
class MatrixConsoleQuestion(NamedTuple)
```

How to ask for cells in a matrix form in a console.

The matrix form is not well-suited for console input, so this class
provides guidance on how to ask for cells in a console environment,
where the cells are asked one at a time. The question of each cell
names it by the parts that are switched on below, in the order row
label, column label and CellNamer name, joined with ' / ', such as
'Alice / Mon'. When no part is switched on, or all of them are
empty, the cell is named as by matrix_helpers.cell_name().

**Attributes**:

- `use_help_text` - Whether to display the help text for each cell
  when asking for input in the console without requiring
  the user to explicitly request help. If this is True,
  the help text should be displayed immediately before
  expecting input for that cell. If this is False, the help text
  should only be displayed in response to an explicit request
  from the user, which is the answer ':?' on the console.
- `show_horizontal_label` - If this is True, the label closest to
  the left of the cell asked for in the same row is displayed
  for each cell asked for in the console, or the 1-based row
  number, as in 'Row 2', when the row has no such label.
  If this is False, the horizontal label should not be displayed.
- `show_vertical_label` - If this is True, the label closest above
  the cell asked for in the same column is displayed for each
  cell asked for in the console, or the 1-based column number,
  as in 'Column 3', when the column has no such label.
  If this is False, the vertical label should not be displayed.
- `row_order` - If this is True, the cells should be asked for in
  row-major order, meaning that all cells in a row are asked for
  before moving on to the next row. If False, column-major order
  should be used, meaning that all cells in a column are asked for
  before moving on to the next column.
- `use_cell_namer` - If this is True and the request has a cell_namer,
  the name it gives is displayed for each cell asked for in the
  console, after any labels. An empty name is left out. If this
  is False, the cell_namer is only used in the messages the
  bridge writes itself.

<a id="wizard_ui_bridge.matrix_defs.MatrixRequest"></a>

## MatrixRequest Objects

```python
class MatrixRequest(NamedTuple)
```

Request for a matrix form.

**Attributes**:

- `long_question` - The main question or instruction to display above the
  matrix form. It may be a long string that the UI bridge is
  responsible for wrapping and displaying nicely.
- `ask_cells` - The specification for the cells in the matrix form.
- `dimensions` - The minimum, maximum and default dimensions of the matrix.
- `console_question` - How a console bridge asks for the cells.
- `partial_validator` - Optional callback for early per-cell feedback.
- `cell_namer` - Optional callback naming a cell in the messages the
  bridge writes itself, see CellNamer.

<a id="wizard_ui_bridge.form_helpers"></a>

# wizard\_ui\_bridge.form\_helpers

Helpers shared by the WizardUiBridge form and matrix form questions.

Every Ask*Field of a form derives from the Ask*Cell of a matrix form, so
the helpers that only need what a field and a cell have in common take a
cell, and serve both questions.

<a id="wizard_ui_bridge.form_helpers.live_validator_of"></a>

#### live\_validator\_of

```python
def live_validator_of(
    partial_validator: Optional[PartialFormValidator],
    live_validator: Optional[LiveFormValidator]
) -> Optional[LiveFormValidator]
```

Return the validator a caller of ask_form() gave, as a live one.

ask_form() takes the deprecated partial_validator next to its
replacement live_validator until version 2.0, when partial_validator
and this function will be removed. A bridge that overrides ask_form()
calls this first. The deprecated partial_validator issues a
DeprecationWarning, pointing at the caller of ask_form(), and is
wrapped so that it gets the index 0 where a live validator gets None,
as if row 0 had changed. Raises TypeError when both are given.

<a id="wizard_ui_bridge.form_helpers._as_live"></a>

#### \_as\_live

```python
def _as_live(old: PartialFormValidator) -> LiveFormValidator
```

Return a live validator that calls old with 0 in place of None.

<a id="wizard_ui_bridge.form_helpers.nullable_choice"></a>

#### nullable\_choice

```python
def nullable_choice(field: AskField) -> bool
```

Return whether field is a nullable choice field.

The base WizardUiBridge.supports_form_field() rejects such a field,
since a bridge written before ask_choice() took nullable cannot ask
one. Each bridge in this package supports it.

<a id="wizard_ui_bridge.form_helpers.unanswered_value"></a>

#### unanswered\_value

```python
def unanswered_value(cell: AskCell) -> Optional[PrefillValueType]
```

Return the value of an input that fails its own check.

Such an input reads as not answered: an empty list for a
multi-choice, whose answer always holds a list, and None otherwise.

<a id="wizard_ui_bridge.form_helpers.initial_answer"></a>

#### initial\_answer

```python
def initial_answer(field: AskCell) -> AnswerCell
```

Return the starting answer for a field or input cell.

The value is the field's start value, else its default, or the empty
or not-yet-answered state when the field has neither. A choice field
with neither starts as None, which tells a live or partial validator
the choice is not answered yet; a bridge must not leave that None in a
submitted form, unless the field is disabled, see disable_row_idxs of
PartFormValidationResult.
A form field gets its Answer*Field and a matrix cell its Answer*Cell.
A label cell has no answer and must not be passed.

<a id="wizard_ui_bridge.form_helpers._starting_value"></a>

#### \_starting\_value

```python
def _starting_value(cell: AskCell) -> Optional[PrefillValueType]
```

Return the value an input cell or field starts with.

A multi-choice with neither a start value nor a default starts with
nothing selected.

<a id="wizard_ui_bridge.form_helpers.answer_of"></a>

#### answer\_of

```python
def answer_of(ask: AskCell, value: Optional[PrefillValueType]) -> AnswerCell
```

Return the answer holding value for a form field or an input cell.

A form field gets its Answer*Field and a matrix cell its Answer*Cell,
so a bridge reads a field and a cell the same way. value must have
the answer type of ask (see PrefillValueType), where an integer is
accepted for a float, a list of str is needed for a multi-choice, a
bool for a yes/no, and None is accepted wherever the answer value is
Optional. A label cell has no answer and must not be passed.

<a id="wizard_ui_bridge.form_helpers._optional"></a>

#### \_optional

```python
def _optional(value: Optional[PrefillValueType],
              kind: type[_T]) -> Optional[_T]
```

Return value, which must be None or an instance of kind.

<a id="wizard_ui_bridge.form_helpers._float_value"></a>

#### \_float\_value

```python
def _float_value(value: Optional[PrefillValueType]) -> Optional[float]
```

Return value as a float, accepting an integer as float defaults do.

<a id="wizard_ui_bridge.form_helpers._text_like_answer"></a>

#### \_text\_like\_answer

```python
def _text_like_answer(
        ask: AskCell,
        value: Optional[PrefillValueType]) -> Optional[AnswerCell]
```

Return the answer of a text, integer or path ask, else None.

<a id="wizard_ui_bridge.form_helpers._choice_answer"></a>

#### \_choice\_answer

```python
def _choice_answer(ask: AskCell,
                   value: Optional[PrefillValueType]) -> Optional[AnswerCell]
```

Return the answer of a yes/no, choice or multi-choice, else None.

<a id="wizard_ui_bridge.form_helpers._number_answer"></a>

#### \_number\_answer

```python
def _number_answer(ask: AskCell,
                   value: Optional[PrefillValueType]) -> Optional[AnswerCell]
```

Return the answer of a float, date or time ask, else None.

<a id="wizard_ui_bridge.form_helpers._temporal_answer"></a>

#### \_temporal\_answer

```python
def _temporal_answer(ask: AskCell,
                     value: Optional[PrefillValueType]) -> AnswerCell
```

Return the answer of a date-time or duration ask.

<a id="wizard_ui_bridge.form_helpers.valid_prefills"></a>

#### valid\_prefills

```python
def valid_prefills(
        fields: Sequence[AskField], changed: Optional[int],
        prefill_values: PrefillValues
) -> Iterator[tuple[int, PrefillValueType]]
```

Yield the prefill requests a bridge should apply, validated.

Each yielded (index, value) pair is ready to place into the row's
input. A prefill aimed at the changed row is skipped, so writing back
never fights the user's current edit; with changed None no row is
skipped. A row index outside the form
raises IndexError and a value whose Python type does not match the
field raises TypeError, since both are validator bugs. A choice value
not among the field's choices, any prefill of a sensitive text field,
a negative duration, which no text can show, and a multi-choice value
with no valid member, are dropped instead, so a portable validator
stays safe. A multi-choice value keeps only its
members that are valid choices.

<a id="wizard_ui_bridge.form_helpers._check_row"></a>

#### \_check\_row

```python
def _check_row(fields: Sequence[AskField], index: int) -> None
```

Raise when a prefill row index lies outside the form.

<a id="wizard_ui_bridge.form_helpers.prefill_value"></a>

#### prefill\_value

```python
def prefill_value(cell: AskCell, value: PrefillValueType,
                  where: str) -> Optional[PrefillValueType]
```

Return the value to apply for a prefill, or None to drop it.

cell is the input field or cell the prefill is aimed at, and where
names its place, such as 'row 2', in the error message. The rules are
those of valid_prefills(). Raises TypeError when value's Python type
does not match cell.

<a id="wizard_ui_bridge.form_helpers._ordered_prefill"></a>

#### \_ordered\_prefill

```python
def _ordered_prefill(cell: AskCell, value: PrefillValueType,
                     where: str) -> Optional[PrefillValueType]
```

Return an ordered cell's prefill, None to drop it, or raise for it.

An integer or float cell takes a number, and a date cell takes a
date that is not a datetime, so a datetime is never mistaken for a
plain date. Each temporal cell takes exactly its own type. Raises
TypeError for a wrong type; a negative duration is dropped.

<a id="wizard_ui_bridge.form_helpers._multi_prefill"></a>

#### \_multi\_prefill

```python
def _multi_prefill(cell: AskMultiChoiceCell, value: PrefillValueType,
                   where: str) -> Optional[list[str]]
```

Return the valid members of a multi-choice prefill, or None.

<a id="wizard_ui_bridge.form_helpers._need"></a>

#### \_need

```python
def _need(value: PrefillValueType, where: str, wanted: type) -> None
```

Raise TypeError when value is not an instance of wanted.

<a id="wizard_ui_bridge.form_helpers._bad_type"></a>

#### \_bad\_type

```python
def _bad_type(where: str) -> NoReturn
```

Raise a TypeError for a prefill value of the wrong type.

<a id="wizard_ui_bridge.form_helpers.prefilled_field"></a>

#### prefilled\_field

```python
def prefilled_field(field: AskCell,
                    prefill: Optional[PrefillValueType]) -> AskCell
```

Return a form field or input cell that starts with prefill.

The console bridge asks a field or cell with a prefill, or with the
answer the user gave before stepping back to it, as its start_value.
Unlike a default, a start value keeps nullable, so the user can still
empty the answer. A prefill of None starts the field with its
default, which is empty for a nullable field. A prefill that cannot
serve as a valid start value, such as an integer or date outside the
field's bounds or a multi-choice selection of more than max_select
choices, is ignored so the field keeps its own start. The prefill
has already been checked against the field type by valid_prefills()
or matrix_helpers.valid_cell_prefills(), or is an earlier answer. A
label cell must not be passed. An integer too large for a float
field is such an ignored prefill.

<a id="wizard_ui_bridge.form_helpers.kept_secret"></a>

#### kept\_secret

```python
def kept_secret(
        cell: AskCell, earlier: Optional[PrefillValueType],
        value: Optional[PrefillValueType]) -> Optional[PrefillValueType]
```

Return the answer of a cell asked again, keeping an earlier secret.

A sensitive text cell cannot start with the answer the user gave it
before stepping back, so an empty answer keeps that earlier answer
instead of erasing it. Any other answer is returned as it is.

<a id="wizard_ui_bridge.form_helpers.typed_prefill"></a>

#### typed\_prefill

```python
def typed_prefill(field: AskCell,
                  value: PrefillValueType) -> Optional[PrefillValueType]
```

Return the answer value a prefill gives, as if the user typed it.

A prefill that cannot serve as a valid start value, see
prefilled_field(), fails the field's own check, so like such typed
input it reads as not answered, see unanswered_value().

<a id="wizard_ui_bridge.form_helpers._start_a"></a>

#### \_start\_a

```python
def _start_a(field: AskCell,
             value: Optional[PrefillValueType]) -> Optional[AskCell]
```

Return field starting with value, for the first field group.

<a id="wizard_ui_bridge.form_helpers._start_b"></a>

#### \_start\_b

```python
def _start_b(field: AskCell, value: Optional[PrefillValueType]) -> AskCell
```

Return field starting with value, for the second field group.

<a id="wizard_ui_bridge.bridge"></a>

# wizard\_ui\_bridge.bridge

User interface bridge for a wizard asking a user questions.

This module defines the abstract bridge between the wizard and a user
interface, the navigation requests a bridge raises to steer wizard flow,
and the column and cell descriptors used by table questions. Concrete
console and graphical bridges derive from WizardUiBridge.

An application that drives the wizard is responsible for implementing
the typed ask methods of its bridge, together with show(). A concrete
bridge implements ask_text(), ask_choice(), ask_multi() and ask_yes_no();
ask_path() has a permanent base implementation that a bridge may override
for a native file or directory picker.

A GUI, textual, curses or web application should override ask_form() and
ask_matrix_form() to show the whole form or matrix at once, so the user sees
every question together and answers them in any order. The base
implementations are permanent and suitable for a console text interface.
The permanent base ask_table() asks the table through ask_matrix_form(),
so a bridge gets a table question shown the way it shows a matrix form.

A GUI, textual, curses or web application should also override ask_path() to
provide a native file or directory picker. The base implementation asks for
text and validates the path.

<a id="wizard_ui_bridge.bridge.WizardUiBridge"></a>

## WizardUiBridge Objects

```python
class WizardUiBridge()
```

Bridge between the wizard and the user interface.

This is an abstract base class for a bridge between the wizard and
the user interface. Provide concrete classes of this bridge to allow
the wizard to use a console text user interface or a graphical user
interface.

A concrete bridge implements ask_text(), ask_choice(), ask_multi(),
ask_yes_no() and show(). It may override ask_path() for a native file
or directory picker; otherwise the base implementation asks for text
and validates the path. It may override ask_form() and
ask_matrix_form() to show the whole form or matrix at once, so the
user sees every question together and answers them in any order.
Overriding ask_form(), ask_matrix_form() and ask_path() is strongly
recommended for a GUI, textual, curses or web application. The base
ask_table() asks through ask_matrix_form(), so a bridge only overrides
ask_table() for a table widget of its own.

Any ask method may raise a WizardNavigation subclass to request back,
cancel-level or abort instead of returning an answer.

Every typed ask method and ask_table() take a keyword-only help_text,
which a console bridge shows when the user asks for help. A GUI
bridge that overrides ask_form() and ask_matrix_form() may ignore it.
The base class calls an ask method of a derived bridge that lacks the
help_text parameter without it, and issues a DeprecationWarning, so
an older bridge keeps working until it is updated.

The typed ask methods also take a keyword-only start_value, the value
the question starts with, separate from the default that an empty
answer gives (see Start value in wizard_ui_bridge.matrix_cell_defs).
A path question takes it in its PathAskOptions. The base class calls
a typed ask method of a derived bridge that lacks start_value with
the start value as the default instead, not nullable, and issues a
DeprecationWarning; the user then cannot empty the answer. Likewise
it asks a nullable choice cell of a matrix form or table through an
ask_choice() that lacks nullable as a choice that is not nullable.

ask_form() and ask_form_w_fake() take the validator of the form as
live_validator. The older partial_validator is deprecated and will
be removed in version 2.0. A bridge that overrides ask_form() should
accept both, and turn them into one validator with
wizard_ui_bridge.form_helpers.live_validator_of(). ask_form_w_fake()
passes a live validator as partial_validator to an ask_form() override
that lacks live_validator, and issues a DeprecationWarning.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask a free-text question and return the entered text.

The application is responsible for implementing this method with
a real text-entry control. The base class has no implementation.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `nullable` - When True an empty answer is reported as None.
  When False an empty answer with no default is the
  empty string.
- `default` - The value returned by an empty answer, or None for
  no default. Not allowed together with nullable.
- `sensitive` - True when the bridge must avoid echoing the
  entered text, such as for passwords. Neither a
  default nor a start_value is allowed for a
  sensitive question.
- `start_value` - The text the question starts with, or None to
  start with the default. The user may keep it,
  change it or empty it, and an emptied answer
  gives what an empty answer gives, so it may be
  combined with nullable. A console bridge shows
  it as the answer Enter keeps and offers ':e' to
  empty it.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The entered or kept text, default for an empty answer with a
  default, or None for an empty answer when nullable.

**Raises**:

- `ValueError` - default is given together with sensitive or
  nullable, or start_value together with sensitive.
- `NotImplementedError` - The bridge does not implement ask_text().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_int"></a>

#### ask\_int

```python
def ask_int(question: str,
            re_ask_reason: Optional[str] = None,
            *,
            nullable: bool = False,
            min_value: Optional[int] = None,
            max_value: Optional[int] = None,
            default: Optional[int] = None,
            start_value: Optional[int] = None,
            help_text: Optional[str] = None) -> Optional[int]
```

Ask for an integer, optionally within inclusive bounds.

The base implementation uses ask_text() and re-asks until the
answer is empty when allowed or parses as an integer in range. A
derived bridge may override it with a direct numeric control.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `nullable` - When True an empty answer is reported as None.
  When False an empty answer with no default will be
  re-asked until a valid answer is entered.
- `min_value` - The minimum allowed value, or None for no lower bound.
  The min value is inclusive.
- `max_value` - The maximum allowed value, or None for no upper bound.
  The max value is inclusive.
- `default` - The value returned by an empty answer, or None for
  no default. Not allowed together with nullable.
- `start_value` - The value the question starts with, or None to
  start with the default, as for ask_text(). It
  must lie within the bounds.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The entered or kept integer, default for an empty answer with
  a default, or None for an empty answer when nullable.

**Raises**:

- `ValueError` - min_value exceeds max_value, default or
  start_value is outside the bounds, or default is
  given together with nullable.
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_path"></a>

#### ask\_path

```python
def ask_path(question: str,
             re_ask_reason: Optional[str] = None,
             *,
             options: Optional[PathAskOptions] = None,
             help_text: Optional[str] = None) -> Optional[Path]
```

Ask a question for a path and return the accepted path.

A derived bridge may override this method to provide a native file
or directory picker. The base implementation is permanent and
asks for text through ask_text(), then validates the answer.

**Arguments**:

- `question` - The question to ask the user.
- `re_ask_reason` - The reason for re-asking the question.
- `options` - Path options, including the default and start_value.
  None only rejects existing directories.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The accepted path, a default path, or None when nullable.
  PathAskOptions does not allow both a default and nullable.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question and return the chosen boolean.

Yes/no questions are asked through this method, and the
application is responsible for implementing it with a real yes/no
interface, such as a pair of yes and no buttons in a graphical
bridge or a y/n prompt in a console bridge. The base class has no
implementation.

**Arguments**:

- `question` - The yes/no question to ask.
- `default` - The value to use when the user makes no explicit
  choice.
- `re_ask_reason` - The reason for re-asking the question, for
  instance that the user's answer was invalid.
- `start_value` - The value the question starts with, or None to
  start with the default. A console bridge shows
  it as the answer Enter keeps and offers ':e' for
  the default.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The user's choice as a boolean.

**Raises**:

- `NotImplementedError` - The bridge does not implement ask_yes_no().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask the user to pick exactly one of choices and return it.

The return value is one of choices, or None for no choice when
nullable. An empty answer selects default, so default must name
one of choices; when default is None an empty answer counts as no
choice, which is None when nullable and is re-asked otherwise.
The overloads type the result as str when nullable is left out
or False, so existing callers need no None check.

The application is responsible for implementing this method with
a real single-choice control, such as a drop-down or a set of
radio buttons in a graphical bridge, that offers an explicit
empty entry when nullable. A derived bridge repeats the two
overloads on its override. The base class has no implementation.

**Arguments**:

- `question` - The question to ask the user.
- `choices` - The choices to offer, in display order.
- `default` - The choice selected by an empty answer, or None to
  require an explicit choice. Not allowed together
  with nullable.
- `re_ask_reason` - The reason for re-asking, shown before the
  first question when not None.
- `nullable` - When True the user may select no choice, which is
  reported as None.
- `start_value` - The choice the question starts with, or None to
  start with the default. It must be one of
  choices. An emptied answer gives what an empty
  answer gives, so it may be combined with
  nullable. A console bridge shows it as the
  answer Enter keeps and offers ':e' to empty it.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The chosen value, one of choices, or None for no choice when
  nullable.

**Raises**:

- `ValueError` - default or start_value is not one of choices,
  or default is given together with nullable. A
  bridge checks this with
  arg_types.check_choice_args().
- `NotImplementedError` - The bridge does not implement ask_choice().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask the user to pick several of choices and return them.

The result holds the chosen values in the order of choices, with
a count between min_select and max_select; max_select None means
no upper bound, and 0 <= min_select <= max_select <= len(choices).
An empty answer selects default, or selects nothing when default
is None. A default names distinct choices, at most max_select of
them, but may name fewer than min_select so that the user makes
the rest of the selection deliberately.

The application is responsible for implementing this method with
a real multi-selection control, such as a list of check boxes or
a multi-select list in a graphical bridge. The base class has no
implementation.

**Arguments**:

- `question` - The question to ask the user.
- `choices` - The choices to offer, in display order.
- `default` - The values pre-selected by an empty answer, or None.
- `min_select` - The smallest acceptable number of choices.
- `max_select` - The largest acceptable number of choices, or None
  for no upper bound.
- `re_ask_reason` - The reason for re-asking, shown before the
  first question when not None.
- `start_value` - The values selected when the question starts,
  or None to start with the default. It follows
  the rules of a default. Emptying the selection
  selects nothing, not the default. A console
  bridge shows it as the answer Enter keeps and
  offers ':e' to select nothing.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The chosen values, each one of choices, in choices order.

**Raises**:

- `ValueError` - The bounds cannot be satisfied, or default or
  start_value names a value that is not a choice,
  names a choice twice or names more than
  max_select choices. A
  bridge checks this with
  arg_types.check_multi_args().
- `NotImplementedError` - The bridge does not implement ask_multi().
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_table"></a>

#### ask\_table

```python
def ask_table(columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              *,
              re_ask_reason: Optional[str] = None,
              partial_check: Optional[PartialCheck] = None,
              min_rows: Optional[int] = None,
              max_rows: Optional[int] = None,
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Ask the user to fill in a table and return its cells.

The bridge shows a table whose columns are described by columns
and whose rows start from cells. Each row in cells holds one
TableCell per column. Read-only columns show the fixed text in
each cell, such as a column of parameter names, while editable
columns show pre-filled or empty values the user may change.

The base implementation is permanent. It asks the table as a
matrix form with ask_matrix_form(), so a bridge that shows a
matrix form shows a table the same way. Row 0 of the matrix is a
header row of bold labels with the column headers, and each table
row is the matrix row below it. A read-only cell is a label, and
an editable cell is a text cell, or a choice cell when it has
choices, with help_text as its help text, its value as its
start_value and the nullable of its TableCell. Each row the user
adds below the starting rows is built from the cells shared by
every starting row, as bridge_helpers.new_row_template() does,
with every column editable. A starting row the user deletes and
adds again comes back as that starting row, with its read-only
cells and its start values, since a matrix builds each row from
its place in the cell specification. A console names each cell by the
read-only texts of its row and its column header. A bridge may
override this method to show its own table widget, and the
helpers in wizard_ui_bridge.bridge_helpers fill a table one cell
at a time for a bridge that asks one question at a time.

How an empty editable cell is reported follows its TableCell: a
nullable cell reports None, a free-text cell reports an empty
string, and a cell with choices treats empty as not yet a valid
value. A pre-filled cell starts with its value, and the user may
keep it, change it or empty it.

When partial_check is given, the bridge calls it after the user
changes a cell, passing the whole table as it currently stands
and the (row, column) position of the changed cell, both 0-based.
The callback returns (accepted, message); the bridge uses message
to give early feedback. The callback must tolerate empty or partly
filled cells. A bridge should, where its user interface makes it
reasonable, refuse to accept the table while the check rejects a
cell the user has changed, but the caller must not rely on that:
a bridge may only show the message, so the wizard must validate
the final table. In the base implementation the partial validator
of ask_matrix_form() checks the changed cell first, then the other
cells the user has changed, and gives the message of the first
cell rejected, prefixed with its cell name when it is not the
changed cell. A cell the user has not changed is not checked. So
a bridge whose ask_matrix_form() refuses an invalid matrix refuses
the table too, while the base console ask_matrix_form() only shows
the message.

**Arguments**:

- `columns` - Description of each column, in left-to-right order.
- `cells` - Starting rows, each a list of one TableCell per column.
- `question` - The question or instruction shown above the table.
- `re_ask_reason` - The reason for re-asking, for instance that a
  value failed validation.
- `partial_check` - Optional callback for early per-cell feedback.
  It receives the current table and the changed
  (row, column) position and returns an accepted
  flag and a message.
- `min_rows` - Minimum number of rows the user must leave in the
  table, or None when rows are fixed to the rows in
  cells. A variable number of rows requires both
  min_rows and max_rows to be non-None, and
  0 <= min_rows <= len(cells) <= max_rows.
- `max_rows` - Maximum number of rows the user may grow the table
  to, or None when rows are fixed to the rows in
  cells. A variable number of rows requires both
  min_rows and max_rows to be non-None.
- `help_text` - A help text for the question, or None for no help.
  A console bridge shows it when the user asks for
  help. A GUI bridge that overrides ask_form() and
  ask_matrix_form() may ignore it.
  

**Returns**:

  The complete table as rows of cells, including the read-only
  columns, with one cell per column in each row. Each cell is
  the final string the user left; an empty cell is None when
  nullable or when it has choices, and an empty string for free
  text otherwise.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column,
  or a variable number of rows breaks
  0 <= min_rows <= len(cells) <= max_rows.
- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_form"></a>

#### ask\_form

```python
def ask_form(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill in a form and return the answers.

The bridge shows a form whose fields are described by ask_fields.
The base implementation is permanent and suitable for a console
text interface: it shows long_question, then asks each field in
turn with the typed ask methods ask_text(), ask_int(),
ask_yes_no(), ask_path(), ask_choice() and ask_multi(), and
returns one AnswerField per field in the same order. A field's
help text is shown before the field is asked, and is also passed
as help_text, so a console user can ask to see it again.

Any serious application or library using GUI, textual, curses or
web interfaces should override this method to show the whole form
at once, so the user sees every question together and answers them
in any order. In such an implementation ask_form is typically a
dialog or form window with long_question and re_ask_reason shown
above a grid with two columns: the left column a label with the
field's short question, and the right column an input widget.

See wizard_ui_bridge.form_defs for the AskFields, and the
description of how each field type is typically implemented in a GUI
or textual interface.

When live_validator is given, the base implementation calls it
first for the whole form, with None, without showing its message,
and then after each field is answered, passing the current answers
and the index of the field just answered. It shows the returned
message when the form is not valid, and skips asking the fields
listed in disable_row_idxs, which keep their current answer: the
latest answer or prefill, else their start value, default or
not-yet-answered value. Each prefill is applied to the answers at
once, as if the user had typed it, also to a disabled field, and
is the start value of its
field when that field is asked. WizardBack steps to the previous asked
field, which starts with the answer the user gave it (a sensitive
field keeps it on an empty answer); from the
first field it propagates so the wizard steps to the previous
question.

The verdict of live_validator is advisory to the caller. A bridge
that overrides this method should call it with None when the form
is first shown, to find the rows that start disabled and any
prefills, but show its message only once the user has changed the
form or tried to submit it. It should, where its user interface
makes it reasonable, refuse to accept the form while the verdict
is not valid, but the caller must not rely on that: the base
implementation only shows the message, so the wizard must validate
the final answers.

**Arguments**:

- `long_question` - The main question or instruction to the user,
  typically shown above the form. It may be long
  string that the UI bridge is responsible for
  wrapping and displaying nicely.
- `ask_fields` - Description of each field in the form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
- `partial_validator` - Deprecated, use live_validator. It will be
  removed in version 2.0. It is called as
  live_validator, but with 0 in place of None.
- `live_validator` - Optional callback for live feedback on the
  partly filled form. It receives the current
  answers and the changed field index, or None
  when no field has changed yet, and returns a
  PartFormValidationResult.
  

**Returns**:

  One AnswerField per AskField, in the order of ask_fields.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.
- `TypeError` - Both partial_validator and live_validator are given.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Return True when the bridge can show the given form field.

A bridge that overrides ask_form() may not yet support all
the AskField types. This method returns True when the bridge can
show the given field, and False when it cannot. The base implementation
returns True only for the field types the oldest form bridges support,
so a bridge that overrides ask_form() should override this method as
well. The base implementation returns False for a nullable choice
field, since a bridge written before ask_choice() took nullable
cannot ask one; a bridge whose ask_choice() supports nullable
overrides this method to accept it.

**Arguments**:

- `field` - The form field to check.

**Returns**:

  True if the bridge can show the field, False otherwise.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_form_w_fake"></a>

#### ask\_form\_w\_fake

```python
def ask_form_w_fake(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill in a form faking unsupported field types.

This is a temporary migration aid for a wizard that uses field types
the bridge does not yet support. It replaces each unsupported field
with a supported field that asks the question and inserts a live
form validator that guides the answer to something that can be
converted to the unsupported field type. ask_form() is then called
with the modified fields and validator, and the answers are converted
back to the original field types before returning.

**Arguments**:

- `long_question` - The main question or instruction to the user,
  typically shown above the form. It may be long
  string that the UI bridge is responsible for
  wrapping and displaying nicely.
- `ask_fields` - Description of each field in the form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
- `partial_validator` - Deprecated, use live_validator. It will be
  removed in version 2.0. It is called as
  live_validator, but with 0 in place of None.
- `live_validator` - Optional callback for live feedback on the
  partly filled form. It receives the current
  answers and the changed field index, or None
  when no field has changed yet, and returns a
  PartFormValidationResult.
  

**Returns**:

  One AnswerField per AskField, in the order of ask_fields.

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.
- `RuntimeError` - The bridge cannot show any field type that would
  allow the requested field types to be faked, so
  the form cannot be shown at all.
- `TypeError` - Both partial_validator and live_validator are given.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.ask_matrix_form"></a>

#### ask\_matrix\_form

```python
def ask_matrix_form(request: MatrixRequest,
                    *,
                    re_ask_reason: Optional[str] = None) -> AnswerCells
```

Ask the user to fill in values in the cells of a matrix form.

The bridge shows a matrix shaped form whose cells are described
by request.ask_cells, in the shape request.dimensions.default.
When the minimum and maximum dimensions differ, the user may
append or delete the last row or column within those bounds.

The base implementation is permanent and suitable for a console
text interface. It shows request.long_question and re_ask_reason,
then asks each enabled input cell in turn with the typed ask
methods, in the order and with the cell names that
request.console_question gives. When the matrix may be resized,
ask_choice() offers to append or delete the last row or column:
at the end of the matrix, where an empty answer is done, and when
the number of cells in a line may change, also after the first
row (or column, in column order) with input cells, so the user
can set the width before the other rows are asked. An appended
row or column asks its new cells at once. Each cell is asked with
its help text as help_text, and the resize menu with a help text
that explains its actions; the help text of a cell is also shown
before the cell is asked when request.console_question has
use_help_text set. WizardBack steps back to the previously asked
cell, and from the first cell propagates so the wizard steps to
the previous question.

In the base implementation the partial validator is called first
for the whole matrix, without showing its message, then after each
cell is answered and after each change of shape. Its message is
shown when the matrix is not valid, its disabled cells are skipped
and keep their answers, and each prefill is applied to the answers
at once, as if the user had typed it, also to a disabled cell, and
is the start value of its cell when that cell is asked. A cell
asked again after WizardBack starts with the answer the user gave
it. The message is advisory only: the matrix is returned even when
it is not valid, so the wizard must check the answers.

Any serious application or library using GUI, textual, curses or
web interfaces should override this method to show the whole matrix
form at once, so the user sees all the cells together and answers them
in any order. In such an implementation ask_matrix_form is typically a
window with request.long_question and re_ask_reason shown above a
grid of rows x columns cells, where each cell shows the AskCell at
its position. The window also has a feed-back area for messages
from request.partial_validator, and for the bridge's own messages
about a single cell, which name the cell with request.cell_namer
or its labels (see wizard_ui_bridge.matrix_helpers). The partial
validator is called when the matrix is first shown, to find the
cells that start disabled, but its message is only shown once
the user has changed the matrix or tried to submit it. Such an
implementation should, where its user interface makes it
reasonable, refuse to submit the matrix while the partial
validator finds it not valid. The caller must not rely on that,
since the base implementation returns an invalid matrix too.

See wizard_ui_bridge.matrix_cell_defs for the cell types and
wizard_ui_bridge.matrix_defs for the request and its validator.

**Arguments**:

- `request` - The MatrixRequest object containing all the details for
  the matrix form.
- `re_ask_reason` - The reason for re-asking, for instance how a
  value failed validation.
  

**Returns**:

  The answers in the final shape of the matrix, one row per
  matrix row: an AnswerCell for each input cell, and None for
  each label cell (AskLabelCell).
  

**Raises**:

- `WizardBack` - The user asked to return to the previous question.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge.WizardUiBridge._show_question"></a>

#### \_show\_question

```python
def _show_question(long_question: str, re_ask_reason: Optional[str]) -> None
```

Show the question of a form, and the reason when re-asked.

<a id="wizard_ui_bridge.bridge.WizardUiBridge._fill_form"></a>

#### \_fill\_form

```python
def _fill_form(ask_fields: AskFields, answers: list[AnswerField],
               validator: Optional[LiveFormValidator]) -> None
```

Ask each enabled field in turn, stepping back on WizardBack.

starts holds the latest answer or prefill of each field, which
the field starts with when it is asked (again). The validator
is first called for the whole form, with None.

<a id="wizard_ui_bridge.bridge.WizardUiBridge._prev_field"></a>

#### \_prev\_field

```python
@staticmethod
def _prev_field(position: int, disabled: set[int]) -> int
```

Return the previous enabled field index, or re-raise WizardBack.

<a id="wizard_ui_bridge.bridge.WizardUiBridge._form_feedback"></a>

#### \_form\_feedback

```python
def _form_feedback(ask_fields: AskFields, answers: list[AnswerField],
                   position: Optional[int],
                   validator: Optional[LiveFormValidator],
                   starts: dict[int, Optional[PrefillValueType]]) -> set[int]
```

Run the validator, show its message, apply prefills, return rows.

Prefills for other rows are validated and applied to the answers
at once, as if the user had typed them, also to a disabled row.
They are kept in starts too, so a row is offered the value as its
start value when it is asked. The message is not shown for the
first call, with position None, when no field has been answered
yet.

<a id="wizard_ui_bridge.bridge.WizardUiBridge._ask_field"></a>

#### \_ask\_field

```python
def _ask_field(field: AskField, position: int,
               starts: dict[int, Optional[PrefillValueType]]) -> AnswerField
```

Ask one form field with the matching typed ask method.

A field with an entry in starts starts with that value, so the
user can keep, edit or empty it; an empty answer to a sensitive
field keeps its earlier answer, see kept_secret(). The answer
refers to field.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.error_file"></a>

#### error\_file

```python
def error_file() -> TextIO
```

Return the stream used for validation diagnostics.

<a id="wizard_ui_bridge.bridge.WizardUiBridge.show"></a>

#### show

```python
def show(message: str) -> None
```

Show a message to the user.

If implementing a graphical user interface, this method should
display the message in a dialog or a message box. If implementing
a console text user interface, this method should print the
message to the console.

**Arguments**:

- `message` - The message to show the user.

<a id="wizard_ui_bridge.bridge._text_of"></a>

#### \_text\_of

```python
def _text_of(value: Optional[Union[int, Path]]) -> Optional[str]
```

Return value as the text a user types for it, or None for None.

<a id="wizard_ui_bridge.duration_style"></a>

# wizard\_ui\_bridge.duration\_style

How a duration is written as text, read back and shown.

One length of time can be written in several ways, and which ways are
clear depends on what the duration means. Hours of work on a task read
well as ``24:00:00`` but mislead as ``1 d``, which suggests a working
day, while the time until a course ends reads well as ``1 w`` but
misleads as ``168:00:00``. A DurationStyle says which ways a duration
cell accepts, which way it shows values in, and which accepted ways are
rewritten into that shown way when the user leaves the cell.

A duration is written as a plain number of seconds, or as parts in
descending order: a number of weeks with ``w``, a number of days with
``d``, then an hour part that is either a number of hours with ``h`` or
a clock ``H:MM:SS``. The first part written, the leading part, names
the DurationFormat of the text, so ``0 d 5 h`` is written in days. Only
the leading part may exceed its normal range (fewer than 7 days, 24
hours, 60 minutes or 60 seconds), only the last part may have a decimal
fraction, and a clock always has all three numbers, since ``5`` in ``05:30``
could mean 5 hours or 5 minutes. Each number is digits, of any script,
with an optional decimal point followed by more digits; unlike a float
field it takes no sign, underscore, exponent or bare point, such as
``.5`` or ``5.``.

parse_duration() reads a text under a style, format_duration() writes a
value in the style's preferred way, duration_hint() describes the
accepted ways, and rewrite_duration() turns accepted text into the
preferred way when the style asks for it.

<a id="wizard_ui_bridge.duration_style.DurationFormat"></a>

## DurationFormat Objects

```python
class DurationFormat(Enum)
```

A way of writing a duration, named by its leading part.

SECONDS is a plain number of seconds, such as ``90`` or ``1.5``.
HOURS is a number of hours, such as ``5 h`` or ``5.5 h``.
CLOCK is hours, minutes and seconds, such as ``4999:15:16``; the
hours may exceed 23.
DAYS starts with a number of days, such as ``2 d``, ``3 d 5 h`` or
``4 d 05:00:00``.
WEEKS starts with a number of weeks, such as ``1 w``, ``1 w 2 d`` or
``1 w 2 d 05:00:00``.

<a id="wizard_ui_bridge.duration_style.DurationStyle"></a>

## DurationStyle Objects

```python
@dataclass(frozen=True)
class DurationStyle()
```

Which ways a duration cell accepts, shows and rewrites.

The default style accepts every format, shows values in days with
short forms, and rewrites nothing.

**Attributes**:

- `accepted` - The formats a user may write; text in another format is
  rejected, and the error suggests the preferred text. It
  must name at least one format.
- `preferred` - The format values are shown in: a start value, a
  default, a prefill and the bounds in a range error. It
  must be accepted. With WEEKS or DAYS preferred, a zero
  leading part is left out while the format that then
  leads is accepted: with HOURS accepted, 5 hours in DAYS
  is shown as ``5 h``, otherwise as ``0 d 5 h``. HOURS
  is preferred at a cost: a value that is no whole number
  of millionths of an hour, such as 20 minutes, is shown
  rounded, as ``0.333333 h``. That shown text then reads
  back as a slightly different value, so an untouched
  start value or default can come back changed, and
  even fall outside min_value or max_value.
- `rewritten` - The accepted formats that a graphical or textual bridge
  rewrites into the preferred format when the user leaves
  a cell holding a valid value. Naming the preferred
  format itself tidies its text, such as ``5:0:0`` into
  ``05:00:00``. A console has no such moment, so it never
  rewrites. Every rewritten format must be accepted.
- `short_forms` - When True, zero parts may be left out, as in ``2 d``
  or ``1 w 5 h``, and values are shown so. When False,
  a text in WEEKS or DAYS must write every part down to
  a full clock, as in ``1 w 0 d 05:00:00``.
- `normalized` - When True, the leading part may exceed its normal
  range only when no larger unit is accepted: with
  WEEKS and DAYS accepted, ``6 d`` is valid but ``8 d``
  must be written ``1 w 1 d``. The preferred format must
  then lead with the largest accepted unit.
  
  A container that is not a frozenset, or a member that is not a
  DurationFormat, raises TypeError; other broken rules raise ValueError.

<a id="wizard_ui_bridge.duration_style.DurationStyle.__post_init__"></a>

#### \_\_post\_init\_\_

```python
def __post_init__() -> None
```

Check that the formats are given right and agree.

<a id="wizard_ui_bridge.duration_style._largest_rank"></a>

#### \_largest\_rank

```python
def _largest_rank(formats: frozenset[DurationFormat]) -> int
```

Return the rank of the largest unit one of the formats leads.

<a id="wizard_ui_bridge.duration_style._check_formats"></a>

#### \_check\_formats

```python
def _check_formats(name: str, formats: frozenset[DurationFormat]) -> None
```

Raise TypeError unless formats is a frozenset of DurationFormat.

<a id="wizard_ui_bridge.duration_style._Part"></a>

## \_Part Objects

```python
@dataclass(frozen=True)
class _Part()
```

One number of a duration text and the unit it counts.

<a id="wizard_ui_bridge.duration_style.duration_hint"></a>

#### duration\_hint

```python
def duration_hint(style: DurationStyle) -> str
```

Return a hint naming the ways a style accepts, largest first.

<a id="wizard_ui_bridge.duration_style.parse_duration"></a>

#### parse\_duration

```python
def parse_duration(text: str,
                   style: DurationStyle) -> tuple[timedelta, DurationFormat]
```

Return the duration a text gives under a style, and its format.

Surrounding whitespace is ignored, and so is the case of the unit
letters. Raises ValueError with a message for the user when the text
is no duration, too large for a timedelta, or breaks a rule of the
style; for a broken rule the message suggests the preferred text.

<a id="wizard_ui_bridge.duration_style._split"></a>

#### \_split

```python
def _split(text: str) -> Optional[tuple[DurationFormat, list[_Part]]]
```

Return the format and parts of a duration text, or None.

<a id="wizard_ui_bridge.duration_style._number"></a>

#### \_number

```python
def _number(text: str) -> Fraction
```

Return a part's number exactly, also a long decimal fraction.

Raises ValueError for more digits than Python converts to an int.

<a id="wizard_ui_bridge.duration_style._total"></a>

#### \_total

```python
def _total(parts: list[_Part]) -> Optional[timedelta]
```

Return the duration the parts add up to, or None when too large.

The sum is exact, rounded once to whole microseconds, half to even
as a timedelta rounds, so no digit the user typed is lost.

<a id="wizard_ui_bridge.duration_style._broken_rule"></a>

#### \_broken\_rule

```python
def _broken_rule(format_: DurationFormat, parts: list[_Part],
                 style: DurationStyle) -> Optional[str]
```

Return why parts in a format break a style's rules, or None.

<a id="wizard_ui_bridge.duration_style._not_accepted"></a>

#### \_not\_accepted

```python
def _not_accepted(format_: DurationFormat, style: DurationStyle) -> str
```

Return why a format a style does not accept is refused.

With a larger unit accepted, the unit of the format may still follow
it, so only leading with it is refused, see _NOT_LEADING.

<a id="wizard_ui_bridge.duration_style._too_large"></a>

#### \_too\_large

```python
def _too_large(parts: list[_Part]) -> Optional[str]
```

Return why the first part at or over its unit's limit is, or None.

<a id="wizard_ui_bridge.duration_style._complete"></a>

#### \_complete

```python
def _complete(format_: DurationFormat, parts: list[_Part]) -> bool
```

Return whether a text writes every part from its leading unit.

Only WEEKS and DAYS have parts to leave out; HOURS and SECONDS are a
single number and CLOCK is always written in full.

<a id="wizard_ui_bridge.duration_style.format_duration"></a>

#### format\_duration

```python
def format_duration(
        value: timedelta,
        style: DurationStyle,
        rounding: Literal['nearest', 'up', 'down'] = 'nearest') -> str
```

Return a duration written in a style's preferred way.

The text reads back under the style as the same value, except that
a preferred HOURS rounds to millionths of an hour: to the nearest by
default, or up or down, such as for a minimum or maximum the text
must not fall outside of. It never rounds past the largest timedelta,
so the text always reads back. Raises ValueError for a negative
duration, which no text gives.

<a id="wizard_ui_bridge.duration_style._leading_format"></a>

#### \_leading\_format

```python
def _leading_format(micro: int, style: DurationStyle) -> DurationFormat
```

Return the format to write a value in, see DurationStyle.preferred.

A preferred WEEKS or DAYS gives way to the smallest accepted format
that still holds the value, so zero leading parts are left out. The
hours of a value under a day lead as HOURS only when they are whole
and short forms are allowed, so no value is rounded.

<a id="wizard_ui_bridge.duration_style._day_parts"></a>

#### \_day\_parts

```python
def _day_parts(micro: int,
               style: DurationStyle,
               lead: bool = False) -> list[str]
```

Return the day and hour parts of a value under a week.

With short forms a zero part is left out, unless it leads, and whole
hours are written with 'h'; without them every part is written and
the hours as a full clock.

<a id="wizard_ui_bridge.duration_style._fraction"></a>

#### \_fraction

```python
def _fraction(micro: int) -> str
```

Return the decimals of a count of millionths, or '' for none.

<a id="wizard_ui_bridge.duration_style._seconds_text"></a>

#### \_seconds\_text

```python
def _seconds_text(micro: int) -> str
```

Return a value as a plain number of seconds.

<a id="wizard_ui_bridge.duration_style._hours_text"></a>

#### \_hours\_text

```python
def _hours_text(micro: int, offset: int) -> str
```

Return a value as hours with 'h', rounded to millionths of an hour.

A millionth of an hour is 3600 microseconds; the offset added before
dividing rounds it, see _ROUNDING, at most to the largest timedelta.

<a id="wizard_ui_bridge.duration_style._clock_text"></a>

#### \_clock\_text

```python
def _clock_text(micro: int) -> str
```

Return a value as a clock ``HH:MM:SS``, the hours unbounded.

<a id="wizard_ui_bridge.duration_style.rewrite_duration"></a>

#### rewrite\_duration

```python
def rewrite_duration(text: str, style: DurationStyle) -> str
```

Return text in the preferred way when a style rewrites its format.

Text that is no valid duration under the style, or whose format is
not rewritten, is returned unchanged.

<a id="wizard_ui_bridge.factory"></a>

# wizard\_ui\_bridge.factory

Factory selecting a text-mode user interface bridge.

The wizard talks to the user through a WizardUiBridge. This factory
returns a Textual full-screen bridge when Textual is installed and the
streams are a real terminal, and falls back to the console bridge
otherwise, such as when output is redirected, when running under tests,
or where Textual is not available. The fallback keeps the library
importable and usable even if Textual has been uninstalled.

Textual is an optional dependency, installed with the extra
`wizard-ui-bridge[textual]`. The Textual bridge is therefore imported
only when it is about to be used, and asking for it without Textual
installed raises ImportError instead of degrading silently.

This factory chooses between text-mode bridges only. An application with
a graphical user interface constructs a graphical bridge itself instead:
WizardUiBridgeTk from the companion package wizard-tk-bridge for Tkinter,
or a bridge of its own for another toolkit.

<a id="wizard_ui_bridge.factory.textual_installed"></a>

#### textual\_installed

```python
def textual_installed() -> bool
```

Return whether the optional textual package is installed.

<a id="wizard_ui_bridge.factory.load_textual_bridge"></a>

#### load\_textual\_bridge

```python
def load_textual_bridge() -> type[WizardUiBridge]
```

Return the Textual bridge class, importing it on demand.

Textual is only imported here, so that a program that never asks
for the Textual bridge never pays for importing Textual. The
availability check keeps the missing-package case a clear
ImportError, while any other import error in the Textual bridge
itself is still reported as the error it is.

**Raises**:

- `ImportError` - If the optional textual package is not installed.

<a id="wizard_ui_bridge.factory.UiBridgeType"></a>

## UiBridgeType Objects

```python
class UiBridgeType(Enum)
```

Type of wizard user interface bridge.

AUTO: Auto-select the best bridge based on the environment.
      This will use Textual if it is installed and the streams
      are a terminal, else a console bridge.
TEXTUAL: Use the Textual bridge, even if it might fail.
CONSOLE: Use the console bridge, even if Textual could be used.

<a id="wizard_ui_bridge.factory.make_text_ui_bridge"></a>

#### make\_text\_ui\_bridge

```python
def make_text_ui_bridge(
        stdout_file: TextIO,
        stdin_file: TextIO,
        stderr_file: TextIO,
        bridge_type: UiBridgeType = UiBridgeType.AUTO) -> WizardUiBridge
```

Return a Textual bridge for a terminal, else a console bridge.

**Arguments**:

- `stdout_file` - Stream the console bridge prints to, also checked
  for being a terminal.
- `stdin_file` - Stream the console bridge reads from, also checked
  for being a terminal.
- `stderr_file` - Stream the console bridge prints errors to.
- `bridge_type` - Type of bridge to use. Defaults to AUTO.
  If AUTO, select the best bridge based on the environment.
  If TEXTUAL, use the Textual bridge that might fail.
  If CONSOLE, use the console bridge.
  

**Raises**:

- `ImportError` - If TEXTUAL is asked for but textual is not installed.
  

**Returns**:

  A Textual bridge when Textual is installed and both streams are
  a terminal, otherwise a console bridge.

<a id="wizard_ui_bridge.factory._is_tty"></a>

#### \_is\_tty

```python
def _is_tty(stream: TextIO) -> bool
```

Return whether a stream reports that it is a terminal.

<a id="wizard_ui_bridge._table"></a>

# wizard\_ui\_bridge.\_table

Variable-row table editing of the console bridge.

This module holds the console row-menu editor used when the console
bridge is asked for a variable-row table. The descriptor for rows added
at run time is bridge_helpers.new_row_template(), shared with the base
WizardUiBridge.ask_table().

The console editor shows the whole table as a numbered overview each
round and then asks one action prompt last, so the actions and any
re-ask reason stay visible after a long table has scrolled off the
screen. A row number edits that row, ':+' adds a row and ':- N' deletes
row N, while a blank answer accepts the table. Asked for help, the action
prompt explains these actions, followed by the help text of the table.
Editing a row reuses the same per-cell helpers as a fixed table, so choice
cells, the erase token, the help text and per-cell navigation behave
identically.

<a id="wizard_ui_bridge._table._ADD_ROW"></a>

#### \_ADD\_ROW

appends a row in the variable-row console table editor

<a id="wizard_ui_bridge._table._DEL_ROW"></a>

#### \_DEL\_ROW

deletes a row in the variable-row console table editor

<a id="wizard_ui_bridge._table._VarTable"></a>

## \_VarTable Objects

```python
class _VarTable()
```

Mutable state and editing for a variable-row console table.

A row number edits that row cell by cell, ':+' appends a row and
edits it, ':- N' deletes row N, and a blank answer accepts the table.
A row added to the table is fully editable, even in a column that is
read-only in the template rows, as in the matrix form that the base
WizardUiBridge.ask_table() asks.

<a id="wizard_ui_bridge._table._VarTable.__init__"></a>

#### \_\_init\_\_

```python
def __init__(columns: Sequence[TableColumn], cells: list[list[TableCell]],
             partial_check: Optional[PartialCheck], min_rows: int,
             max_rows: int, help_text: Optional[str]) -> None
```

Start from the given rows and remember the bounds and help.

<a id="wizard_ui_bridge._table._VarTable.step"></a>

#### step

```python
def step(ask: AskReader, reason: Optional[str]) -> bool
```

Run one menu round; return True when the table is accepted.

<a id="wizard_ui_bridge._table._VarTable._accepted"></a>

#### \_accepted

```python
def _accepted() -> bool
```

Return whether the table can be accepted, else set the reason.

Every cell must hold a final value, see TableCell, also a cell
the user never edited: an empty choice cell that is not nullable
is refused, and an empty free-text cell that is not nullable is
accepted as an empty string, as when a fixed table asks it.

<a id="wizard_ui_bridge._table._VarTable._empty_required"></a>

#### \_empty\_required

```python
def _empty_required() -> Iterator[tuple[int, int, TableCell]]
```

Yield each empty editable cell that is not nullable.

<a id="wizard_ui_bridge._table._VarTable._menu_help"></a>

#### \_menu\_help

```python
def _menu_help() -> str
```

Return the explanation of the menu actions and the table help.

<a id="wizard_ui_bridge._table._VarTable._add"></a>

#### \_add

```python
def _add(ask: AskReader) -> None
```

Append one editable row, up to max_rows, then edit it.

<a id="wizard_ui_bridge._table._VarTable._delete"></a>

#### \_delete

```python
def _delete(arg: str) -> None
```

Delete the row named by a one-based number, down to min_rows.

<a id="wizard_ui_bridge._table._VarTable._edit"></a>

#### \_edit

```python
def _edit(ask: AskReader, token: str) -> None
```

Edit the row named by a one-based number.

<a id="wizard_ui_bridge._table._VarTable._edit_row"></a>

#### \_edit\_row

```python
def _edit_row(ask: AskReader, row: int) -> None
```

Walk the editable cells of one row, back to the menu on back.

<a id="wizard_ui_bridge._table._VarTable._fill_one"></a>

#### \_fill\_one

```python
def _fill_one(ask: AskReader, row: int, col: int) -> None
```

Ask one editable cell and store its accepted value.

<a id="wizard_ui_bridge._table._VarTable._row_cells"></a>

#### \_row\_cells

```python
def _row_cells(row: int) -> list[TableCell]
```

Return the cells of a row, an added row with its current values.

A cell is named by the read-only texts of its row, and an added
row has none of its own, so it is named by what the user entered.

<a id="wizard_ui_bridge._table._VarTable._editable"></a>

#### \_editable

```python
def _editable(row: int, col: int) -> bool
```

Return whether one cell can be edited in the console table.

<a id="wizard_ui_bridge._table._run_variable_table"></a>

#### \_run\_variable\_table

```python
def _run_variable_table(ask: AskReader, show: Callable[[str], None],
                        columns: Sequence[TableColumn],
                        cells: list[list[TableCell]], question: str,
                        re_ask_reason: Optional[str],
                        partial_check: Optional[PartialCheck], min_rows: int,
                        max_rows: int,
                        help_text: Optional[str]) -> list[list[Optional[str]]]
```

Edit a variable-row table through the console row-menu interface.

<a id="wizard_ui_bridge._table._overview_lines"></a>

#### \_overview\_lines

```python
def _overview_lines(columns: Sequence[TableColumn],
                    table: list[list[Optional[str]]]) -> list[str]
```

Return the numbered overview lines for a variable-row table.

<a id="wizard_ui_bridge._table._column_widths"></a>

#### \_column\_widths

```python
def _column_widths(lines: list[list[str]]) -> list[int]
```

Return the widest text in each column across the given lines.

<a id="wizard_ui_bridge._table._overview_line"></a>

#### \_overview\_line

```python
def _overview_line(cells: list[str], widths: list[int]) -> str
```

Return one space-padded overview line, without trailing spaces.

<a id="wizard_ui_bridge._table._cell_text"></a>

#### \_cell\_text

```python
def _cell_text(value: Optional[str]) -> str
```

Return the overview display text for one cell value.

<a id="wizard_ui_bridge._textual_matrix"></a>

# wizard\_ui\_bridge.\_textual\_matrix

The matrix form screen of the Textual bridge.

A matrix form asks a grid of cells at once. :class:`_MatrixApp` shows one
widget per cell of the current shape in a grid that scrolls both ways: a
label for an AskLabelCell, in bold or italics when the cell asks for it,
and for every other cell a compact input built by
wizard_ui_bridge._textual_cell, the same input a form row shows but
narrower by default and with a narrow '…' button for a path or date.

The optional partial validator runs when the matrix is first shown and
after every change of a cell and of the shape, to disable irrelevant
cells, apply prefills and show advisory feedback. Its message is first
shown once the user changes the matrix or submits it, so a fresh matrix
does not open with a complaint. On submit every enabled cell is
validated, so a submitted matrix is always complete, and the keyboard
focus moves to the first cell that fails its own check. Such a cell is
framed in the error colour and named in the shared status line by the
CellNamer of the request, or else by its labels.

When the minimum and maximum dimensions of the request differ, buttons
append or delete the last row or column, each disabled at its bound. The
first enabled input of an appended row or column gets the keyboard focus
and is scrolled into view. A delete button keeps the focus, as a pressed
Textual button takes it, so the user can delete again, until it is
disabled at its bound and the focus passes to the first enabled input.

<a id="wizard_ui_bridge._textual_matrix._MatrixCell"></a>

## \_MatrixCell Objects

```python
@dataclass(frozen=True)
class _MatrixCell()
```

One built matrix cell: its AskCell, widget and input.

A label cell has no input.

<a id="wizard_ui_bridge._textual_matrix._MatrixCell.answer"></a>

#### answer

```python
def answer() -> Optional[AnswerCell]
```

Return the current answer of the cell, or None for a label.

<a id="wizard_ui_bridge._textual_matrix._MatrixCell.error"></a>

#### error

```python
def error() -> Optional[str]
```

Return the cell's own validation error, or None when valid.

<a id="wizard_ui_bridge._textual_matrix._build_cell"></a>

#### \_build\_cell

```python
def _build_cell(ask: AskCell, position: CellPosition) -> _MatrixCell
```

Return the label or compact input of one cell, not yet mounted.

Both get the id 'cell_{row}_{column}'.

<a id="wizard_ui_bridge._textual_matrix._label"></a>

#### \_label

```python
def _label(ask: AskLabelCell, widget_id: str) -> Static
```

Return the label of a label cell, wrapped at its width hint.

The text is shown as it is, not as Textual markup.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp"></a>

## \_MatrixApp Objects

```python
class _MatrixApp(_NavApp[AnswerCells])
```

A grid of label and input cells that asks a whole matrix form.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(request: MatrixRequest, messages: list[str]) -> None
```

Store the request; the cells are built when composed.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp.answers"></a>

#### answers

```python
def answers() -> list[list[Optional[AnswerCell]]]
```

Return the current answers, one list per row of the shape.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, the grid, the buttons, status and footer.

The cells of the default shape are built here, since a Textual
input can only be built while the app is running.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._resize_buttons"></a>

#### \_resize\_buttons

```python
def _resize_buttons() -> list[Button]
```

Return the resize buttons of each dimension that may change.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp.on_mount"></a>

#### on\_mount

```python
def on_mount() -> None
```

Size the grid, validate it, and focus the first enabled input.

The focus goes to the submit button instead when no cell is an
enabled input, never to the scroll around the cells, see
_FormApp.on_mount(). The validator's message is not shown yet.
The inputs record their answers as seen, also after its prefills,
so neither the change event Textual posts as it mounts an input
nor a first prefill is taken as an edit by the user.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._input_changed"></a>

#### \_input\_changed

```python
@on(Input.Changed)
def _input_changed(event: Input.Changed) -> None
```

React to a change of a text-like cell.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._input_blurred"></a>

#### \_input\_blurred

```python
@on(Input.Blurred)
def _input_blurred(event: Input.Blurred) -> None
```

Tidy the text of a cell the user has left, see CellInput.tidy().

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._select_changed"></a>

#### \_select\_changed

```python
@on(Select.Changed)
def _select_changed(event: Select.Changed) -> None
```

React to a change of a choice cell.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._checkbox_changed"></a>

#### \_checkbox\_changed

```python
@on(Checkbox.Changed)
def _checkbox_changed(event: Checkbox.Changed) -> None
```

React to a change of a yes/no cell.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._multi_changed"></a>

#### \_multi\_changed

```python
@on(SelectionList.SelectedChanged)
def _multi_changed(event: SelectionList.SelectedChanged[int]) -> None
```

React to a change of a multi-choice cell.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._dialog_clicked"></a>

#### \_dialog\_clicked

```python
@on(Button.Pressed, '.browse, .pick')
def _dialog_clicked(event: Button.Pressed) -> None
```

Open the directory picker or calendar of the clicked cell.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._submit_clicked"></a>

#### \_submit\_clicked

```python
@on(Button.Pressed, '#submit')
def _submit_clicked(_event: Button.Pressed) -> None
```

Submit the matrix when the submit button is pressed.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp.action_submit"></a>

#### action\_submit

```python
def action_submit() -> None
```

Validate the whole matrix and exit with its answers when valid.

The partial validator runs first, so the cells it disables are not
checked. Every enabled cell must then pass its own check, and the
first that does not gets the keyboard focus. Last the validator
must accept the matrix.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._add_row"></a>

#### \_add\_row

```python
@on(Button.Pressed, f'#{ADD_ROW}')
async def _add_row(_event: Button.Pressed) -> None
```

Append a row of fresh cells, up to the maximum row count.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._add_column"></a>

#### \_add\_column

```python
@on(Button.Pressed, f'#{ADD_COLUMN}')
async def _add_column(_event: Button.Pressed) -> None
```

Append a column of fresh cells, up to the maximum column count.

Each new cell is mounted after the last cell of its row, since
the grid places its children row by row.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._remove_row"></a>

#### \_remove\_row

```python
@on(Button.Pressed, f'#{REMOVE_ROW}')
async def _remove_row(_event: Button.Pressed) -> None
```

Delete the last row, down to the minimum row count.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._remove_column"></a>

#### \_remove\_column

```python
@on(Button.Pressed, f'#{REMOVE_COLUMN}')
async def _remove_column(_event: Button.Pressed) -> None
```

Delete the last column, down to the minimum column count.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._new_cell"></a>

#### \_new\_cell

```python
def _new_cell(position: CellPosition) -> _MatrixCell
```

Return the cell the request gives for a position, not mounted.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._grid"></a>

#### \_grid

```python
def _grid() -> Grid
```

Return the grid holding the cell widgets.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._set_grid_columns"></a>

#### \_set\_grid\_columns

```python
def _set_grid_columns() -> None
```

Lay the grid out in as many columns as the current shape.

A shape with no columns has no cells, so one grid column is kept.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._remove"></a>

#### \_remove

```python
async def _remove(cells: Sequence[_MatrixCell]) -> None
```

Remove the widgets of deleted cells from the grid.

The removal is awaited, so a cell appended later may reuse an id.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._added"></a>

#### \_added

```python
def _added(line: Sequence[CellPosition], pressed: str) -> None
```

Settle an appended row or column, re-validate and focus it.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._reshaped"></a>

#### \_reshaped

```python
def _reshaped(pressed: str) -> None
```

Update the resize buttons and re-validate the whole matrix.

The focus stays on the resize button the user just pressed, the
id pressed, unless an appended row or column takes it. A button
disabled at its bound cannot keep the focus, so it passes to the
first enabled input, as when the matrix is first shown, and not to
whichever widget Textual moves it to.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._allowed"></a>

#### \_allowed

```python
def _allowed() -> dict[str, bool]
```

Return for each resize action whether the bounds allow it.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._update_resizers"></a>

#### \_update\_resizers

```python
def _update_resizers() -> None
```

Disable each resize button whose action the bounds forbid.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._settle"></a>

#### \_settle

```python
def _settle(positions: Iterable[CellPosition]) -> None
```

Record the answers of mounted input cells as seen.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._changed"></a>

#### \_changed

```python
def _changed(widget_id: Optional[str]) -> None
```

React to a cell change with live feedback and cell enabling.

Typing the '?' token into a date cell opens its calendar.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._show_live"></a>

#### \_show\_live

```python
def _show_live(changed: Optional[CellPosition],
               message: Optional[str]) -> None
```

Report an edited cell's own error, else the validator message.

The changed cell comes first, then the other cells the user has
edited, in matrix order, so a cell keeps its error until it is
fixed, also when a prefill or a resize changes another cell. A
cell disabled by the validator is skipped, as on submit.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._input_of"></a>

#### \_input\_of

```python
def _input_of(widget_id: Optional[str]) -> Optional[CellInput]
```

Return the input a widget id belongs to, None if it is gone.

An event of a cell in a row or column just deleted has a position
outside the current shape.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._validate"></a>

#### \_validate

```python
def _validate(changed: Optional[CellPosition], live: bool) -> Optional[str]
```

Run the partial validator and return its message when invalid.

The disabled cells of its result are applied, and while the user
edits (live) its prefills too, which are ignored on submit.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._apply_disabled"></a>

#### \_apply\_disabled

```python
def _apply_disabled(positions: tuple[CellPosition, ...]) -> None
```

Enable or disable each input to match the validator result.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._apply_prefills"></a>

#### \_apply\_prefills

```python
def _apply_prefills(prefills: PrefillCellValues,
                    changed: Optional[CellPosition]) -> None
```

Write the validator's valid prefills into their cell inputs.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._first_invalid"></a>

#### \_first\_invalid

```python
def _first_invalid() -> Optional[CellPosition]
```

Return the first enabled cell failing its own check, or None.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._cell_error"></a>

#### \_cell\_error

```python
def _cell_error(position: CellPosition) -> Optional[str]
```

Return one cell's own error, prefixed with the cell's name.

The whole matrix shares one status line, so naming the cell, by
the CellNamer of the request or by its labels, makes clear which
cell a message refers to.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._report"></a>

#### \_report

```python
def _report(position: Optional[CellPosition], message: str) -> None
```

Show a message, framing the input of the cell it complains of.

A message given no position, such as one from the partial
validator, is about the whole matrix, so no cell is framed.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._focus_first"></a>

#### \_focus\_first

```python
def _focus_first(positions: Sequence[CellPosition]) -> bool
```

Reveal the first enabled input, else the first of the cells.

Returns whether an input got the focus.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._focusable"></a>

#### \_focusable

```python
def _focusable(position: CellPosition) -> bool
```

Return whether a cell is an enabled input.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._reveal"></a>

#### \_reveal

```python
def _reveal(position: CellPosition) -> None
```

Scroll a cell into view, focusing it when it is focusable.

The scroll waits for the next refresh, so a cell just appended
has been laid out and has a place to scroll to.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._positions"></a>

#### \_positions

```python
def _positions() -> Iterator[CellPosition]
```

Yield every position of the current shape, row by row.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._asks"></a>

#### \_asks

```python
def _asks() -> list[list[AskCell]]
```

Return the AskCells of the current shape, one list per row.

<a id="wizard_ui_bridge._textual_matrix._MatrixApp._cell"></a>

#### \_cell

```python
def _cell(position: CellPosition) -> _MatrixCell
```

Return the built cell at a position of the current shape.

<a id="wizard_ui_bridge._calendar"></a>

# wizard\_ui\_bridge.\_calendar

A modal month calendar for the Textual date and date-time inputs.

A date field or cell, and the date part of a date-time field or cell,
are shown in the Textual form and matrix form as a text input paired
with a Pick button. Pressing that button, or typing the '?' token into
the input, opens this modal calendar. The user steps between months and
years, moves between the days of the shown month with the arrow keys,
and clicks a day to return it; Escape or the Cancel button returns
nothing so the input is left unchanged. Days outside a field's or
cell's inclusive bounds are shown disabled, so the calendar only offers
acceptable dates.

<a id="wizard_ui_bridge._calendar._CalendarScreen"></a>

## \_CalendarScreen Objects

```python
class _CalendarScreen(ModalScreen[Optional[date]])
```

Modal month calendar returning the date the user clicks.

The screen opens on a seed month and offers day buttons for that
month, greying the days outside the inclusive minimum and maximum.
Month and year buttons move the view, a day button returns its date,
and Escape or Cancel returns None so the field keeps its value. The
seed day is focused on opening and the arrow keys move the focus
between the enabled days of the shown month, so a day can be picked
without the mouse.

<a id="wizard_ui_bridge._calendar._CalendarScreen.__init__"></a>

#### \_\_init\_\_

```python
def __init__(seed: date, minimum: Optional[date],
             maximum: Optional[date]) -> None
```

Store the seed month, its day and the inclusive day bounds.

<a id="wizard_ui_bridge._calendar._CalendarScreen.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the title, the navigation, the day grid and footer.

<a id="wizard_ui_bridge._calendar._CalendarScreen.on_mount"></a>

#### on\_mount

```python
async def on_mount() -> None
```

Fill the day grid and focus the seed month's starting day.

<a id="wizard_ui_bridge._calendar._CalendarScreen._show_month"></a>

#### \_show\_month

```python
async def _show_month() -> None
```

Show the current month's title and rebuild the day grid.

The old day widgets are removed before the new ones are mounted,
so navigating to another month never leaves two cells sharing a
day id.

<a id="wizard_ui_bridge._calendar._CalendarScreen._grid_widgets"></a>

#### \_grid\_widgets

```python
def _grid_widgets() -> Iterator[Widget]
```

Yield the weekday headers and then one widget per day cell.

<a id="wizard_ui_bridge._calendar._CalendarScreen._day_widget"></a>

#### \_day\_widget

```python
def _day_widget(day: int) -> Widget
```

Return a blank cell for a padding day, else a day button.

<a id="wizard_ui_bridge._calendar._CalendarScreen._day_disabled"></a>

#### \_day\_disabled

```python
def _day_disabled(day: int) -> bool
```

Return whether a day of the shown month is out of bounds.

<a id="wizard_ui_bridge._calendar._CalendarScreen._pressed"></a>

#### \_pressed

```python
@on(Button.Pressed)
async def _pressed(event: Button.Pressed) -> None
```

Route a button press to navigation, a day, or cancel.

The press is stopped here, so a host behind the modal screen never
takes it for a press of one of its own buttons.

<a id="wizard_ui_bridge._calendar._CalendarScreen.action_cancel"></a>

#### action\_cancel

```python
def action_cancel() -> None
```

Close the calendar without returning a date.

<a id="wizard_ui_bridge._calendar._CalendarScreen.action_step_day"></a>

#### action\_step\_day

```python
def action_step_day(delta: int) -> None
```

Move focus by delta days within the shown month, if possible.

The arrow keys step one day left or right and one week up or
down. A step off the month, or onto a disabled day, is ignored,
so the focus stays on a selectable day of the shown month. With
no day focused, such as after stepping to another month, an arrow
key focuses the seed day or the nearest enabled day instead, so
the keys reach the days of every month shown.

<a id="wizard_ui_bridge._calendar._CalendarScreen._focus_start_day"></a>

#### \_focus\_start\_day

```python
def _focus_start_day() -> None
```

Focus the seed day, or the nearest enabled day of the month.

<a id="wizard_ui_bridge._calendar._CalendarScreen._focused_day"></a>

#### \_focused\_day

```python
def _focused_day() -> Optional[int]
```

Return the day number of the focused day button, or None.

<a id="wizard_ui_bridge._calendar._CalendarScreen._focus_day"></a>

#### \_focus\_day

```python
def _focus_day(day: int) -> None
```

Focus a day's button when it is in the month and enabled.

<a id="wizard_ui_bridge._calendar._CalendarScreen._nearest_enabled"></a>

#### \_nearest\_enabled

```python
def _nearest_enabled(target: int) -> Optional[int]
```

Return the enabled day nearest target, or None when none are.

<a id="wizard_ui_bridge.calendar_helpers"></a>

# wizard\_ui\_bridge.calendar\_helpers

Month calendar helpers shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the Textual bridge of this package and the Tk bridge of the
wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge.

A date field or cell, and the date part of a date-time field or cell,
can be picked from a month calendar. These helpers hold the calendar
logic that does not depend on the user interface toolkit: the weekday
headers and weeks of a month, stepping between months, which days lie
outside the bounds, the month the calendar opens on, and the input text
for a picked day. The text is read with wizard_ui_bridge.parse, so the
calendar agrees with the input on the accepted text.

<a id="wizard_ui_bridge.calendar_helpers.WEEKDAYS"></a>

#### WEEKDAYS

The weekday headers, from Monday, as month_weeks() lays out a week.

<a id="wizard_ui_bridge.calendar_helpers.NAV_ACTIONS"></a>

#### NAV\_ACTIONS

The navigation actions shift_month() takes, in the order shown.

<a id="wizard_ui_bridge.calendar_helpers.month_weeks"></a>

#### month\_weeks

```python
def month_weeks(year: int, month: int) -> list[list[int]]
```

Return the weeks of a month as day numbers, 0 for padding days.

<a id="wizard_ui_bridge.calendar_helpers.shift_month"></a>

#### shift\_month

```python
def shift_month(year: int, month: int, action: str) -> tuple[int, int]
```

Return the year and month reached by one navigation action.

The action is one of NAV_ACTIONS; any other action raises ValueError.
A step that would leave the supported date range stays on the month
shown, so the view never wraps around to the other end of a year.

<a id="wizard_ui_bridge.calendar_helpers.day_out_of_range"></a>

#### day\_out\_of\_range

```python
def day_out_of_range(day: date, minimum: Optional[date],
                     maximum: Optional[date]) -> bool
```

Return whether a day lies outside the inclusive date bounds.

<a id="wizard_ui_bridge.calendar_helpers.date_of"></a>

#### date\_of

```python
def date_of(value: Optional[object]) -> Optional[date]
```

Return the date part of a date or datetime, or None.

<a id="wizard_ui_bridge.calendar_helpers.calendar_seed"></a>

#### calendar\_seed

```python
def calendar_seed(field: AskCell,
                  text: str) -> tuple[date, Optional[date], Optional[date]]
```

Return the calendar seed date and its inclusive day bounds.

The field is a date or date-time field or cell, and text its input.
A date-time field's bounds are its date parts, so the calendar offers
the acceptable days and the input validates the exact date-time. The
seed is the typed date, else the default, else today moved within
the bounds, so an empty input opens on a month with days to pick.

<a id="wizard_ui_bridge.calendar_helpers._clamped"></a>

#### \_clamped

```python
def _clamped(day: date, minimum: Optional[date],
             maximum: Optional[date]) -> date
```

Return day, moved to the nearer bound when it lies outside them.

<a id="wizard_ui_bridge.calendar_helpers.combined_text"></a>

#### combined\_text

```python
def combined_text(field: AskCell, picked: date, current: str) -> str
```

Return the input text for a picked date, keeping any typed time.

The field is a date or date-time field or cell, and current the text
of its input before the pick. A date-time keeps the time and time
zone typed in current; without a readable one it gets midnight in
the time zone of the field's own date-times, see _field_zone().

<a id="wizard_ui_bridge.calendar_helpers._field_zone"></a>

#### \_field\_zone

```python
def _field_zone(field: AskDateTimeCell) -> Optional[tzinfo]
```

Return the time zone of a date-time field's own values, if any.

The start value, default and bounds all have a time zone or all have
none, see check_bounds(), so the first one given tells which zone a
picked date-time needs to be accepted. None when none is given.

<a id="wizard_ui_bridge._textual_nav"></a>

# wizard\_ui\_bridge.\_textual\_nav

The base screen of the Textual bridge, which turns keys into navigation.

Every screen of the Textual bridge derives from _NavApp, so the keys
that ask to go back or cancel the current level work the same way on
every screen.

<a id="wizard_ui_bridge._textual_nav._NavApp"></a>

## \_NavApp Objects

```python
class _NavApp(App[_T])
```

Base screen translating navigation keys into wizard requests.

A subclass lays out one question. ctrl+b records a request to go
back and ctrl+o a request to cancel the current level; the mnemonic
for ctrl+o is "out one level". Both exit the screen with no value so
the bridge can raise the matching request. The built-in ctrl+q quit
also exits with no value, which the bridge treats as an abort. These
keys avoid the editing shortcuts that the text input widget binds,
so they work on every screen.

<a id="wizard_ui_bridge._textual_nav._NavApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__() -> None
```

Initialize with no pending navigation request.

<a id="wizard_ui_bridge._textual_nav._NavApp.action_nav_back"></a>

#### action\_nav\_back

```python
def action_nav_back() -> None
```

Record a request to return to the previous question.

The name avoids App.action_back, the built-in screen-history
action, so this records a wizard back request instead.

<a id="wizard_ui_bridge._textual_nav._NavApp.action_nav_cancel"></a>

#### action\_nav\_cancel

```python
def action_nav_cancel() -> None
```

Record a request to cancel the current level.

<a id="wizard_ui_bridge.parse"></a>

# wizard\_ui\_bridge.parse

Text parsing and formatting shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the console and Textual bridges of this package and the Tk bridge of
the wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge. A bridge of your
own should prefer the stable helpers of wizard_ui_bridge.bridge_helpers,
wizard_ui_bridge.form_helpers, wizard_ui_bridge.matrix_helpers and
wizard_ui_bridge.duration_style.

The float, date, time, date-time and duration form fields and matrix
cells, the typed cells, all need to turn the text of a user into a typed
value and a typed value back into text. This module holds that shared
conversion, together with the human-readable hints and error messages,
and the same for the text of an integer cell, so every bridge agrees on
the accepted text. Every Ask*Field derives from its Ask*Cell, so each
function taking a cell takes a field too.

A duration is read and written as the DurationStyle of its field or
cell says, see wizard_ui_bridge.duration_style, so every function that
turns a typed value into text takes the field or cell too. Dates, times
and date-times use the ISO 8601 forms accepted by the standard library
fromisoformat() parsers.

The text helpers of wizard_ui_bridge.bridge_helpers and
wizard_ui_bridge.duration_style that the bridges use together with
these are re-exported here, so a bridge finds all its parsing in one
module.

<a id="wizard_ui_bridge.parse.TYPED_CELLS"></a>

#### TYPED\_CELLS

The typed cell classes, each the base of one typed form field class.

<a id="wizard_ui_bridge.parse.parse_float"></a>

#### parse\_float

```python
def parse_float(text: str) -> Optional[float]
```

Return a finite float from text, or None when not a number.

The text is read as Python's float() reads it: surrounding whitespace,
a sign, underscores between digits, the decimal digits of any script,
a decimal point with digits on one side only, such as '.5', and an
exponent are accepted. An infinity or NaN is not a number here.

<a id="wizard_ui_bridge.parse.parse_date"></a>

#### parse\_date

```python
def parse_date(text: str) -> Optional[date]
```

Return an ISO date from text, or None when not a valid date.

<a id="wizard_ui_bridge.parse._day_end"></a>

#### \_day\_end

```python
def _day_end(pattern: re.Pattern[str], text: str) -> tuple[str, bool]
```

Return text with a time of 24:00 as 00:00, and whether it was.

People write 24:00, or compact 2400, for the end of a day, which is
00:00 of the next day. Only some Python versions read it, so it is
read here, the same way on every version. The pattern finds it in a
time or in a date-time.

<a id="wizard_ui_bridge.parse.parse_time"></a>

#### parse\_time

```python
def parse_time(text: str) -> Optional[time]
```

Return an ISO time from text, or None when not a valid time.

A time of 24:00 is the same time of day as 00:00.

<a id="wizard_ui_bridge.parse.parse_datetime"></a>

#### parse\_datetime

```python
def parse_datetime(text: str) -> Optional[datetime]
```

Return an ISO date-time from text, or None when not valid.

A time of 24:00 is 00:00 of the next day.

<a id="wizard_ui_bridge.parse.is_typed"></a>

#### is\_typed

```python
def is_typed(field: AskCell) -> bool
```

Return whether field is one of the typed fields or cells.

<a id="wizard_ui_bridge.parse.field_hint"></a>

#### field\_hint

```python
def field_hint(field: AskCell) -> str
```

Return the accepted-format hint shown for a typed field or cell.

<a id="wizard_ui_bridge.parse.format_value"></a>

#### format\_value

```python
def format_value(
        field: AskCell,
        value: object,
        rounding: Literal['nearest', 'up', 'down'] = 'nearest') -> str
```

Return the text a typed value of a field or cell round-trips from.

A duration is written in the preferred way of the field's style,
rounded as format_duration() says. Any other value, also of a cell
that is not typed, is written with str().

<a id="wizard_ui_bridge.parse.format_optional"></a>

#### format\_optional

```python
def format_optional(field: AskCell,
                    value: Optional[_OrderedValue]) -> Optional[str]
```

Return value as the text a user types for it, or None for None.

<a id="wizard_ui_bridge.parse.default_text"></a>

#### default\_text

```python
def default_text(field: AskCell) -> str
```

Return the starting text of a typed field or cell.

That is its start value, else its default, formatted, else ''.

<a id="wizard_ui_bridge.parse.ordered_range_error"></a>

#### ordered\_range\_error

```python
def ordered_range_error(field: AskCell, minimum: Optional[object],
                        maximum: Optional[object]) -> str
```

Return the message shown when a typed value is out of range.

A bound is rounded inwards when it is shown rounded, see
format_duration(), so the bound as shown can be typed and accepted.

<a id="wizard_ui_bridge.parse.resolve_typed"></a>

#### resolve\_typed

```python
def resolve_typed(
        field: AskCell, text: Optional[str]
) -> tuple[Optional[PrefillValueType], Optional[str]]
```

Return the typed value for a typed field's or cell's text, and error.

A None text is an empty nullable answer, which is valid and has no
value. Otherwise the text is parsed and range-checked for the field's
type; the error is the reason to re-ask when the value is not usable.

<a id="wizard_ui_bridge.parse._resolve"></a>

#### \_resolve

```python
def _resolve(
        field: AskCell, value: Optional[_OrderedT],
        minimum: Optional[_OrderedT], maximum: Optional[_OrderedT]
) -> tuple[Optional[_OrderedT], Optional[str]]
```

Return a parsed value and no error, or None and the reason why.

<a id="wizard_ui_bridge.parse._zone_error"></a>

#### \_zone\_error

```python
def _zone_error(value: _OrderedValue, minimum: Optional[_OrderedValue],
                maximum: Optional[_OrderedValue], hint: str) -> Optional[str]
```

Return why a value cannot be compared with its bounds, or None.

A time with a time zone cannot be compared with one without, so the
user is asked for a value like the bounds, which all agree on it.

<a id="wizard_ui_bridge.parse._resolve_duration"></a>

#### \_resolve\_duration

```python
def _resolve_duration(field: AskDurationCell,
                      text: str) -> tuple[Optional[timedelta], Optional[str]]
```

Return a duration cell's value for text and no error, or the error.

The parser's own message tells why text breaks the cell's style.

<a id="wizard_ui_bridge.parse.typed_value"></a>

#### typed\_value

```python
def typed_value(field: AskCell, text: str) -> Optional[PrefillValueType]
```

Return the typed value of a typed field or cell for widget text.

An empty text yields the field default, matching how the console form
treats an empty answer; a text of only whitespace is empty too. Other
text is parsed; unparsable or out-of-range text yields None, and the
caller reports the error through typed_error().

<a id="wizard_ui_bridge.parse.typed_error"></a>

#### typed\_error

```python
def typed_error(field: AskCell, text: str) -> Optional[str]
```

Return the parse or range error of a typed field's or cell's text.

Empty text, or text of only whitespace, is accepted when the field is
nullable or has a default, and otherwise reports that a value is
required.

<a id="wizard_ui_bridge.parse.tidy_text"></a>

#### tidy\_text

```python
def tidy_text(field: AskCell, text: str) -> str
```

Return the text a field or cell shows once the user leaves it.

A duration holding a valid value in a format its style rewrites gets
the preferred text for the same value; any other text is kept.

<a id="wizard_ui_bridge.parse.int_answer"></a>

#### int\_answer

```python
def int_answer(
        text: str, nullable: bool, min_value: Optional[int],
        max_value: Optional[int],
        default: Optional[int]) -> tuple[bool, Optional[int], Optional[str]]
```

Return whether an integer answer is final, its value, and a reason.

An empty answer, or one of only whitespace, takes the default, is
None when nullable, or is re-asked otherwise. Any other answer must
parse as an integer that lies within the inclusive bounds. A final
answer has no reason; one to re-ask has no value.

<a id="wizard_ui_bridge.parse.int_value"></a>

#### int\_value

```python
def int_value(cell: AskIntCell, text: str) -> Optional[int]
```

Return the value of an integer field or cell for widget text.

It reads as typed_value() does: empty text, or text of only
whitespace, yields the default, and text that is no integer within
the bounds yields None, reported by int_error().

<a id="wizard_ui_bridge.parse.int_error"></a>

#### int\_error

```python
def int_error(cell: AskIntCell, text: str) -> Optional[str]
```

Return the error of an integer field's or cell's text, or None.

It checks as typed_error() does: empty text, or text of only
whitespace, is accepted when the cell is nullable or has a default.

<a id="wizard_ui_bridge._matrix_console"></a>

# wizard\_ui\_bridge.\_matrix\_console

Ask a matrix form one cell at a time, as a console does.

The base WizardUiBridge.ask_matrix_form() cannot show a grid, so it asks
each input cell in turn with the typed ask methods of the bridge, as the
MatrixConsoleQuestion of the request directs. The cells are walked line
by line: a line is a row in row order and a column in column order, and
an item is one cell of a line.

The walk is a queue of steps: a cell, a line that turns into its cells
when it is reached (so a line asked after the width changed gets the new
width), and a resize menu. When the matrix may be resized, ask_choice()
offers a menu at two points:

- after the first line with input cells, when the number of items may
  change, so the user can set the width before the other lines are
  asked and then fill each line completely, and
- at the end, to append or delete the last line or item, or be done.

An appended line or item asks its new input cells at once, before the
menu is offered again; cells of lines still waiting in the queue are
asked with those lines. Asked for help, a menu explains its actions.
WizardBack steps back to the previously asked
cell that can still be asked, also from a menu, and propagates from the
first cell. The cells passed on the way back are walked again, so a cell
skipped as disabled is asked if it is enabled by then, as in the base
WizardUiBridge.ask_form(). A cell asked again starts with the answer the
user gave it; a sensitive cell, which cannot show it, keeps it on an
empty answer.

A partial validator gets the whole matrix first, without its message
being shown, then each answered cell, and the whole matrix after a
shape change; its message is shown when the matrix is not valid, its
disabled cells are skipped, and each prefill is applied to the answers
at once, as if the user had typed it, also to a disabled cell. It is the
start value of its cell when that cell is asked, so a nullable cell
stays nullable. The message is advisory only: the wizard checks the
returned answers.

<a id="wizard_ui_bridge._matrix_console._Line"></a>

## \_Line Objects

```python
class _Line(NamedTuple)
```

A step asking each input cell of one line, as wide as it is then.

<a id="wizard_ui_bridge._matrix_console._Menu"></a>

## \_Menu Objects

```python
class _Menu(Enum)
```

A resize menu: after the first line with input cells, or at the end.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix"></a>

## ConsoleMatrix Objects

```python
class ConsoleMatrix()
```

A matrix form asked one cell at a time through a bridge.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix.__init__"></a>

#### \_\_init\_\_

```python
def __init__(bridge: 'WizardUiBridge', request: MatrixRequest) -> None
```

Build the cells of the default shape with their start answers.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix.run"></a>

#### run

```python
def run() -> list[list[Optional[AnswerCell]]]
```

Ask the cells and menus and return the answers of the matrix.

**Raises**:

- `WizardBack` - The user stepped back from the first cell.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._first_steps"></a>

#### \_first\_steps

```python
def _first_steps() -> list[Union[CellPosition, _Line, _Menu]]
```

Return the lines to ask with the menus that resizing needs.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._run_step"></a>

#### \_run\_step

```python
def _run_step(step: Union[CellPosition, _Line, _Menu],
              todo: list[Union[CellPosition, _Line, _Menu]]) -> None
```

Run one step, putting any steps it leads to first in todo.

A cell that is not an enabled input cell is passed without asking.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._in_shape"></a>

#### \_in\_shape

```python
def _in_shape(passed: list[CellPosition]) -> list[CellPosition]
```

Return the passed cells that a resize has not deleted.

Only they can be stepped back to, so stepping back never reaches
a deleted cell, nor one appended again in its place.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._back"></a>

#### \_back

```python
def _back(passed: list[CellPosition]) -> list[CellPosition]
```

Return the passed cells from the last one that can be asked.

They are removed from passed, to be walked again from that cell.

**Raises**:

- `WizardBack` - No passed cell can be asked, so the wizard steps
  back instead.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._ask"></a>

#### \_ask

```python
def _ask(position: CellPosition) -> None
```

Ask one input cell, store its answer and run the validator.

The cell starts with its latest answer or prefill, if it has one;
an empty answer to a sensitive cell keeps its earlier answer, see
form_helpers.kept_secret().

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._question"></a>

#### \_question

```python
def _question(position: CellPosition) -> str
```

Return the name of a cell that its question shows.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._menu"></a>

#### \_menu

```python
def _menu(
    menu: _Menu, todo: list[Union[CellPosition, _Line, _Menu]]
) -> list[Union[CellPosition, _Line, _Menu]]
```

Ask a resize menu, resize, and return the steps that follow.

An appended line is asked next, and an appended item in each line
not still waiting in todo, before the menu is offered again.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._label"></a>

#### \_label

```python
def _label(menu: _Menu, add_lines: int, add_items: int) -> str
```

Return the menu text of one resize action.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._menu_help"></a>

#### \_menu\_help

```python
def _menu_help(menu: _Menu) -> str
```

Return the help text that explains the actions of a menu.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._words"></a>

#### \_words

```python
def _words() -> tuple[str, str]
```

Return the words for a line and an item, such as row, column.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._fits"></a>

#### \_fits

```python
def _fits(add_lines: int, add_items: int) -> bool
```

Return whether a resize keeps the matrix within its bounds.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._resizable"></a>

#### \_resizable

```python
def _resizable() -> tuple[bool, bool]
```

Return whether the number of lines, and of items, may change.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._has_input"></a>

#### \_has\_input

```python
def _has_input(line: int) -> bool
```

Return whether a line of the current shape has an input cell.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._askable"></a>

#### \_askable

```python
def _askable(position: CellPosition) -> bool
```

Return whether a cell is an enabled input cell.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._validate"></a>

#### \_validate

```python
def _validate(changed: Optional[CellPosition], quiet: bool = False) -> None
```

Run the partial validator, if any, and keep what it returns.

Its message is shown when the matrix is not valid, unless quiet.
Each prefill is applied to the answers and kept as a start value.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._reshape"></a>

#### \_reshape

```python
def _reshape(shape: MatrixDimension) -> None
```

Change the matrix to shape, deleting or appending at the end.

A remaining cell keeps its answer. A new cell comes fresh from the
specification with its start answer, and the latest answer or
prefill of a deleted cell is dropped.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._kept_cell"></a>

#### \_kept\_cell

```python
def _kept_cell(position: CellPosition, old: MatrixDimension) -> AskCell
```

Return the cell at a position of the old shape, else a new one.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._kept_answer"></a>

#### \_kept\_answer

```python
def _kept_answer(position: CellPosition,
                 old: MatrixDimension) -> Optional[AnswerCell]
```

Return the answer at a position of the old shape, else a new one.

A new answer is the start answer of the cell in self._cells, which
must already have the new shape.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._span"></a>

#### \_span

```python
def _span(shape: MatrixDimension) -> tuple[int, int]
```

Return a shape as (lines, items) in the order cells are asked.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._dimension"></a>

#### \_dimension

```python
def _dimension(lines: int, items: int) -> MatrixDimension
```

Return the shape of a number of lines and items.

<a id="wizard_ui_bridge._matrix_console.ConsoleMatrix._position"></a>

#### \_position

```python
def _position(line: int, item: int) -> CellPosition
```

Return the position of an item of a line.

<a id="wizard_ui_bridge._matrix_console._inside"></a>

#### \_inside

```python
def _inside(position: CellPosition, shape: MatrixDimension) -> bool
```

Return whether a position lies within a shape.

<a id="wizard_ui_bridge._matrix_console._start_answer"></a>

#### \_start\_answer

```python
def _start_answer(cell: AskCell) -> Optional[AnswerCell]
```

Return the answer of a cell before it is asked; None for a label.

<a id="wizard_ui_bridge._fake"></a>

# wizard\_ui\_bridge.\_fake

Fake unsupported typed form fields as text fields.

A wizard may use the float, date, time, date-time or duration form
fields with a bridge that overrides ask_form() but was written before
those field types existed. Such a bridge reports through
supports_form_field() that it cannot show them. This module lets the
wizard still use one form: each unsupported field is shown as a text
field, a wrapping validator parses the text and guides the user to a
convertible value, and the text answers are converted back to the
requested typed answers.

The whole form is shown by the bridge's own ask_form(), so the user still
sees and edits every field together. A bridge may let a form through
while its validator objects, so when an enabled faked field comes back
with text that cannot be converted, the form is asked again, every field
starting with the answer just given and the parse error as the reason.
The parsing, formatting and range messages are shared with the console
and Textual forms and matrix forms through the wizard_ui_bridge.parse
module, so the faked fields accept exactly the same text.

The bridge's ask_form() gets the validator as live_validator, or, with a
DeprecationWarning, as partial_validator when it was written before
live_validator existed.

<a id="wizard_ui_bridge._fake.TYPED_FIELDS"></a>

#### TYPED\_FIELDS

The typed form field classes a bridge may not support.

<a id="wizard_ui_bridge._fake._FakeableBridge"></a>

## \_FakeableBridge Objects

```python
class _FakeableBridge(Protocol)
```

The bridge methods ask_form_faking() relies on.

<a id="wizard_ui_bridge._fake._FakeableBridge.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Return whether the bridge can show the field directly.

<a id="wizard_ui_bridge._fake._FakeableBridge.ask_form"></a>

#### ask\_form

```python
def ask_form(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Show the whole form and return one answer per field.

<a id="wizard_ui_bridge._fake.LiveKwargs"></a>

## LiveKwargs Objects

```python
class LiveKwargs(TypedDict)
```

The keyword arguments that carry a validator to ask_form().

<a id="wizard_ui_bridge._fake.ask_form_faking"></a>

#### ask\_form\_faking

```python
def ask_form_faking(
        bridge: _FakeableBridge, long_question: str, ask_fields: AskFields, *,
        re_ask_reason: Optional[str],
        live_validator: Optional[LiveFormValidator]) -> AnswerFields
```

Show a form, faking the fields the bridge cannot show as text.

Raises RuntimeError when a field is unsupported and cannot be faked.

<a id="wizard_ui_bridge._fake._kept_secrets"></a>

#### \_kept\_secrets

```python
def _kept_secrets(fields: AskFields, earlier: AnswerFields,
                  answers: AnswerFields) -> AnswerFields
```

Return the answers of a form asked again, keeping earlier secrets.

A sensitive field cannot start with its earlier answer, so the
re-asked form shows it empty; see form_helpers.kept_secret().

<a id="wizard_ui_bridge._fake.live_kwargs"></a>

#### live\_kwargs

```python
def live_kwargs(method: Callable[..., object],
                validator: Optional[LiveFormValidator]) -> LiveKwargs
```

Return validator as keyword arguments for a bridge's ask_form().

A method that takes neither live_validator nor **kwargs gets the
validator as partial_validator, which it calls with a row index and
never None, and a DeprecationWarning names the method.

<a id="wizard_ui_bridge._fake._plan"></a>

#### \_plan

```python
def _plan(bridge: _FakeableBridge, field: AskField) -> tuple[AskField, bool]
```

Return the field to show and whether it is a faked text field.

<a id="wizard_ui_bridge._fake._real_answer"></a>

#### \_real\_answer

```python
def _real_answer(field: AskField, is_fake: bool,
                 answer: AnswerField) -> AnswerField
```

Return the answer of a field, converting a faked text answer.

Empty text gives the field default, and text that cannot be
converted gives no value, see parse.typed_value().

<a id="wizard_ui_bridge._fake._real_answers"></a>

#### \_real\_answers

```python
def _real_answers(fields: list[AskField], is_fake: list[bool],
                  answers: AnswerFields) -> AnswerFields
```

Return the answers of the fields, converting the faked ones.

<a id="wizard_ui_bridge._fake._Wrapped"></a>

## \_Wrapped Objects

```python
class _Wrapped()
```

A validator over faked answers wrapping the caller's one.

It converts the faked text answers back to typed answers for the
caller, checks the caller's typed prefills against the requested
fields as valid_prefills() does, converts them to text for the faked
rows, and blocks submit while any enabled faked field holds text that
cannot be converted. It keeps the rows the caller last disabled, so
the returned answers can be checked the same way; a bridge that never
calls it never disabled a row.

<a id="wizard_ui_bridge._fake._Wrapped.__init__"></a>

#### \_\_init\_\_

```python
def __init__(fields: list[AskField], is_fake: list[bool],
             caller: Optional[LiveFormValidator]) -> None
```

Keep the requested fields, which are faked, and the caller.

<a id="wizard_ui_bridge._fake._Wrapped.__call__"></a>

#### \_\_call\_\_

```python
def __call__(answers: AnswerFields,
             changed: Optional[int]) -> PartFormValidationResult
```

Validate the shown answers as the caller's validator would.

<a id="wizard_ui_bridge._fake._convert_prefills"></a>

#### \_convert\_prefills

```python
def _convert_prefills(fields: list[AskField], is_fake: list[bool],
                      prefills: PrefillValues) -> PrefillValues
```

Return checked prefills with faked rows' values turned into text.

<a id="wizard_ui_bridge._fake._fake_guidance"></a>

#### \_fake\_guidance

```python
def _fake_guidance(fields: list[AskField], is_fake: list[bool],
                   answers: AnswerFields, disabled: set[int]) -> Optional[str]
```

Return the first enabled faked field's parse error, or None.

<a id="wizard_ui_bridge._fake.typed_answer"></a>

#### typed\_answer

```python
def typed_answer(field: AskField, value: Optional[object]) -> AnswerField
```

Wrap a typed value in the answer matching a typed field.

<a id="wizard_ui_bridge._fake.fake_field"></a>

#### fake\_field

```python
def fake_field(field: AskField) -> AskTextField
```

Return the text field used to fake an unsupported typed field.

It keeps the question, nullable, width hint, default and start value,
the last two as text, and adds the accepted format to the help.

<a id="wizard_ui_bridge._table_matrix"></a>

# wizard\_ui\_bridge.\_table\_matrix

Ask a table question as a matrix form.

The base WizardUiBridge.ask_table() describes the table as a matrix form
with TableMatrix, asks it with ask_matrix_form() and turns the answers
back into table cells. Row 0 of the matrix is a header of bold labels,
and each table row is the matrix row below it, so table row r is matrix
row r + 1. A read-only cell of a starting row is a label, and an editable
cell is a text cell, or a choice cell when it has choices. The last row
of the cell specification is bridge_helpers.new_row_template() with every
column editable, and the matrix repeats it for each row the user appends
below the starting rows. A matrix builds each row from its place in the
specification, so a starting row that is deleted and appended again is
that starting row again, with its labels and start values.

A TableCell separates the value an input starts with from what an empty
cell means, and so does an Ask*Cell: the value of an editable TableCell
is the start_value of its matrix cell, and its nullable is kept. The
matrix cell has no default, so an emptied cell means what an empty
TableCell means.

The partial check of a table is asked about one cell at a time, so the
partial validator of the matrix remembers each cell the user has changed
and checks the changed cell first, then the other changed cells in row
order. The first rejection is the result, its message prefixed with the
cell name when it is about another cell than the changed one. A bridge
that blocks submitting an invalid matrix thus blocks while any changed
cell is rejected, while a cell the user has not touched, such as an
empty cell of a new row, does not complain before the user reaches it.

<a id="wizard_ui_bridge._table_matrix.TableMatrix"></a>

## TableMatrix Objects

```python
class TableMatrix()
```

A table question described as the cells of a matrix form.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.__init__"></a>

#### \_\_init\_\_

```python
def __init__(columns: Sequence[TableColumn],
             cells: Sequence[Sequence[TableCell]],
             partial_check: Optional[PartialCheck],
             help_text: Optional[str]) -> None
```

Build the matrix cells of the header, starting and new rows.

Each input cell gets help_text as its help text.

**Raises**:

- `ValueError` - A row of cells does not hold one cell per column.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.request"></a>

#### request

```python
def request(question: str, min_rows: Optional[int],
            max_rows: Optional[int]) -> MatrixRequest
```

Return the matrix request of the table.

**Raises**:

- `ValueError` - A variable number of rows, with both min_rows and
  max_rows given, does not satisfy 0 <= min_rows <=
  number of starting rows <= max_rows.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.values"></a>

#### values

```python
def values(answers: AnswerCells) -> list[list[Optional[str]]]
```

Return the table of cell values that matrix answers give.

<a id="wizard_ui_bridge._table_matrix.TableMatrix.cell_name"></a>

#### cell\_name

```python
def cell_name(_answers: AnswerCells, position: CellPosition) -> str
```

Return the name of a cell, such as 'city / Rename to'.

The texts of the read-only cells of the row, or 'Row 2' when it
has none, are followed by the header of the column.

<a id="wizard_ui_bridge._table_matrix.TableMatrix._dimensions"></a>

#### \_dimensions

```python
def _dimensions(min_rows: Optional[int],
                max_rows: Optional[int]) -> MatrixDimensions
```

Return the dimensions of the matrix, with its header row.

The rows are fixed to the starting rows unless both bounds are
given.

<a id="wizard_ui_bridge._table_matrix.TableMatrix._value"></a>

#### \_value

```python
def _value(row: int, column: int,
           answer: Optional[AnswerCell]) -> Optional[str]
```

Return the value of one table cell from its matrix answer.

Only a starting row has labels, and a label keeps the value of its
read-only TableCell.

<a id="wizard_ui_bridge._table_matrix.TableMatrix._validate"></a>

#### \_validate

```python
def _validate(answers: AnswerCells,
              changed: Optional[CellPosition]) -> PartMatrixValidationRes
```

Run the partial check on the cells the user has changed.

changed is remembered as changed by the user, and a remembered
cell outside the matrix, in a deleted row, is forgotten. A new row
later appended there starts unchanged, since a bridge calls the
validator after each change of shape. It is only used as validator
when the table has a partial check.

<a id="wizard_ui_bridge._table_matrix.TableMatrix._check_order"></a>

#### \_check\_order

```python
def _check_order(changed: Optional[CellPosition]) -> list[CellPosition]
```

Return the changed cell, then the other edited cells by row.

<a id="wizard_ui_bridge._table_matrix.TableMatrix._message"></a>

#### \_message

```python
def _message(answers: AnswerCells, position: CellPosition,
             changed: Optional[CellPosition], message: str) -> str
```

Return the message, naming its cell unless it is the changed one.

<a id="wizard_ui_bridge._table_matrix._starting_row"></a>

#### \_starting\_row

```python
def _starting_row(columns: Sequence[TableColumn], row: Sequence[TableCell],
                  help_text: Optional[str]) -> list[AskCell]
```

Return the matrix cells of one starting row of the table.

<a id="wizard_ui_bridge._table_matrix._input_cell"></a>

#### \_input\_cell

```python
def _input_cell(cell: TableCell, help_text: Optional[str]) -> AskCell
```

Return the matrix input cell of one editable table cell.

<a id="wizard_ui_bridge._textual_widgets"></a>

# wizard\_ui\_bridge.\_textual\_widgets

Header, id and message helpers for the Textual screens.

The Textual screens show a header of messages above each question, and
they map widget ids back to form field indexes and matrix cell positions.
These pure helpers are kept apart from the screen classes so the main
bridge module stays small; they hold no screen state. The input of a
field or cell is built by wizard_ui_bridge._textual_cell, and its
calendar is set up by wizard_ui_bridge.calendar_helpers.

A form screen shows every field at once but reports validation in one
shared status line, so the message helper here names the field a message
complains about; without that name the user cannot tell which of the
fields on the screen to correct. A matrix screen names a cell with
wizard_ui_bridge.matrix_helpers.message_name() instead.

<a id="wizard_ui_bridge._textual_widgets._header_widgets"></a>

#### \_header\_widgets

```python
def _header_widgets(messages: list[str], question: str) -> Iterator[Static]
```

Yield one static line per message and one for the question.

The texts are shown as they are, not as Textual markup.

<a id="wizard_ui_bridge._textual_widgets.plain_tooltip"></a>

#### plain\_tooltip

```python
def plain_tooltip(text: Optional[str]) -> Optional[Text]
```

Return a help text as a tooltip shown as it is, not as markup.

<a id="wizard_ui_bridge._textual_widgets._default_index"></a>

#### \_default\_index

```python
def _default_index(choices: Sequence[str],
                   default: Optional[str]) -> Optional[int]
```

Return the index of default, one of choices, or None for none.

<a id="wizard_ui_bridge._textual_widgets._preselected"></a>

#### \_preselected

```python
def _preselected(choices: Sequence[str],
                 default: Optional[Sequence[str]]) -> list[int]
```

Return the indexes of the default values within choices.

<a id="wizard_ui_bridge._textual_widgets._id_numbers"></a>

#### \_id\_numbers

```python
def _id_numbers(widget_id: Optional[str]) -> tuple[int, ...]
```

Return the numbers in the id of a field or cell input or its button.

Such an id is its kind followed by one number for a form field, as in
'field_3', or by a row and a column for a matrix cell, as in
'pick_1_2'. Any other id, such as 'label_2' or 'path_input', gives no
numbers.

<a id="wizard_ui_bridge._textual_widgets._field_index"></a>

#### \_field\_index

```python
def _field_index(widget_id: Optional[str]) -> Optional[int]
```

Return the field index encoded in a field input or button id.

<a id="wizard_ui_bridge._textual_widgets._cell_position"></a>

#### \_cell\_position

```python
def _cell_position(widget_id: Optional[str]) -> Optional[CellPosition]
```

Return the cell position encoded in a cell input or button id.

<a id="wizard_ui_bridge._textual_widgets._field_message"></a>

#### \_field\_message

```python
def _field_message(field: AskField, message: str) -> str
```

Return message named for the form field it complains about.

<a id="wizard_ui_bridge.bridge_helpers"></a>

# wizard\_ui\_bridge.bridge\_helpers

Helpers for implementing a WizardUiBridge.

The names without a leading underscore are the public helpers a bridge
implementation can use to interpret raw user answers the same way the
bundled bridges do, and the messages those bridges show when an answer
is not accepted.

The helpers that read a raw answer take an optional start_value for a
question that starts with a value. An empty answer then keeps the start
value, and the erase token ':e' (ERASE_TOKEN) becomes the empty answer
without a start value: the default, None when nullable, an empty string
for text, and nothing selected for a multi-choice. That is what a GUI
gives when the user empties a pre-filled input. A GUI bridge reading an
input widget passes no start_value, since an empty widget is empty.

<a id="wizard_ui_bridge.bridge_helpers.ERASE_TOKEN"></a>

#### ERASE\_TOKEN

empties a cell, or a console answer with a start value

<a id="wizard_ui_bridge.bridge_helpers.NO_CHOICE"></a>

#### NO\_CHOICE

the entry that selects no choice when nullable

<a id="wizard_ui_bridge.bridge_helpers.check_text_args"></a>

#### check\_text\_args

```python
def check_text_args(default: Optional[str],
                    sensitive: bool,
                    nullable: bool = False,
                    start_value: Optional[str] = None) -> None
```

Raise ValueError when text-question arguments are inconsistent.

A default is allowed neither for sensitive input nor together with
nullable, see arg_types.check_nullable. A start_value is not allowed
for sensitive input.

<a id="wizard_ui_bridge.bridge_helpers.question_with_default"></a>

#### question\_with\_default

```python
def question_with_default(question: str, default: Optional[str]) -> str
```

Return question with a bracketed default when one is given.

<a id="wizard_ui_bridge.bridge_helpers.text_answer"></a>

#### text\_answer

```python
def text_answer(text: str,
                nullable: bool,
                default: Optional[str],
                start_value: Optional[str] = None) -> Optional[str]
```

Return the public text answer for raw text from a bridge.

With a start value an empty text keeps it, and the erase token is an
empty text, see the module docstring.

<a id="wizard_ui_bridge.bridge_helpers.path_answer"></a>

#### path\_answer

```python
def path_answer(
        text: Optional[str],
        options: PathAskOptions) -> tuple[bool, Optional[Path], Optional[str]]
```

Return whether a path answer is final, its value, and retry reason.

Whitespace around the text is dropped, so text of only whitespace is
an empty answer, and a leading ~ stands for the home directory. An
empty answer gives the default, checked and expanded as if the user
had typed it, so every bridge gives the same path for it.

<a id="wizard_ui_bridge.bridge_helpers._empty_path"></a>

#### \_empty\_path

```python
def _empty_path(
        options: PathAskOptions) -> tuple[bool, Optional[Path], Optional[str]]
```

Return what an empty path answer gives: default, None or re-ask.

<a id="wizard_ui_bridge.bridge_helpers._path_error"></a>

#### \_path\_error

```python
def _path_error(path: Path, kind: WizardPathKind) -> Optional[str]
```

Return the validation error for path, or None when accepted.

<a id="wizard_ui_bridge.bridge_helpers._path_exists"></a>

#### \_path\_exists

```python
def _path_exists(path: Path) -> tuple[bool, Optional[str]]
```

Return whether path exists, or an error for an unusable path.

No file system accepts a NUL character in a path.

<a id="wizard_ui_bridge.bridge_helpers._invalid_path"></a>

#### \_invalid\_path

```python
def _invalid_path(error: Exception) -> str
```

Return the reason a path is unusable, as one sentence.

<a id="wizard_ui_bridge.bridge_helpers._path_must_exist"></a>

#### \_path\_must\_exist

```python
def _path_must_exist(kind: WizardPathKind) -> bool
```

Return whether kind requires an existing path.

<a id="wizard_ui_bridge.bridge_helpers._path_must_not_exist"></a>

#### \_path\_must\_not\_exist

```python
def _path_must_not_exist(kind: WizardPathKind) -> bool
```

Return whether kind requires a path that does not exist.

<a id="wizard_ui_bridge.bridge_helpers._path_must_be_file"></a>

#### \_path\_must\_be\_file

```python
def _path_must_be_file(kind: WizardPathKind) -> bool
```

Return whether kind rejects existing directories.

<a id="wizard_ui_bridge.bridge_helpers._path_must_be_dir"></a>

#### \_path\_must\_be\_dir

```python
def _path_must_be_dir(kind: WizardPathKind) -> bool
```

Return whether kind rejects existing files.

<a id="wizard_ui_bridge.bridge_helpers._interpret_yes_no"></a>

#### \_interpret\_yes\_no

```python
def _interpret_yes_no(answer: str | int, default: bool) -> Optional[bool]
```

Map a bridge answer to a yes/no boolean, or None to re-ask.

<a id="wizard_ui_bridge.bridge_helpers._yes_no_from_index"></a>

#### \_yes\_no\_from\_index

```python
def _yes_no_from_index(index: int) -> Optional[bool]
```

Map a 0-based ('yes', 'no') index to a boolean, or None.

<a id="wizard_ui_bridge.bridge_helpers._yes_no_from_text"></a>

#### \_yes\_no\_from\_text

```python
def _yes_no_from_text(text: str) -> Optional[bool]
```

Map yes/no free text to a boolean, or None when unrecognised.

<a id="wizard_ui_bridge.bridge_helpers.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(reader: Callable[[Optional[str]], str | int],
               default: bool,
               re_ask_reason: Optional[str],
               start_value: Optional[bool] = None) -> bool
```

Re-ask through reader until a yes/no answer is understood.

With a start value an empty answer keeps it, and the erase token
gives the default.

<a id="wizard_ui_bridge.bridge_helpers.check_table_rows"></a>

#### check\_table\_rows

```python
def check_table_rows(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> None
```

Raise ValueError unless each row of cells has a cell per column.

<a id="wizard_ui_bridge.bridge_helpers.check_row_bounds"></a>

#### check\_row\_bounds

```python
def check_row_bounds(rows: int, min_rows: Optional[int],
                     max_rows: Optional[int]) -> None
```

Raise ValueError when a variable-row table's bounds are unusable.

The rows are variable when both min_rows and max_rows are given, and
then 0 <= min_rows <= rows <= max_rows must hold, rows being the
number of starting rows.

<a id="wizard_ui_bridge.bridge_helpers.run_table"></a>

#### run\_table

```python
def run_table(ask: AskReader,
              show: Callable[[str], None],
              columns: Sequence[TableColumn],
              cells: list[list[TableCell]],
              question: str,
              re_ask_reason: Optional[str],
              partial_check: Optional[PartialCheck],
              help_text: Optional[str] = None) -> list[list[Optional[str]]]
```

Show one table question and fill its editable cells via ask.

The read-only cells stay fixed and only the editable cells are asked,
one at a time, through the ask reader, which gets help_text to show
when the user asks for help. This is the shared core of a fixed-row
table in any bridge that asks one question at a time.

<a id="wizard_ui_bridge.bridge_helpers._fill_table"></a>

#### \_fill\_table

```python
def _fill_table(ask: AskReader, columns: Sequence[TableColumn],
                cells: list[list[TableCell]], table: list[list[Optional[str]]],
                partial_check: Optional[PartialCheck],
                help_text: Optional[str]) -> None
```

Fill the editable cells, stepping back one cell on WizardBack.

WizardBack from the first editable cell has no earlier cell to
return to, so it propagates and the wizard steps to the previous
question. Cells already filled stay in the table while the user
moves between cells.

<a id="wizard_ui_bridge.bridge_helpers.fill_cell"></a>

#### fill\_cell

```python
def fill_cell(ask: AskReader,
              columns: Sequence[TableColumn],
              row: list[TableCell],
              col: int,
              current: Optional[str],
              check: Callable[[Optional[str]], Optional[str]],
              help_text: Optional[str] = None) -> Optional[str]
```

Ask one editable cell until its value is accepted.

**Arguments**:

- `ask` - The ask reader used to read the cell value.
- `columns` - The table columns, used to build the prompt.
- `row` - The cells of the row being filled.
- `col` - The index of the cell being filled.
- `current` - The cell's current value, kept when the user presses
  enter and shown in the prompt.
- `check` - Records a candidate in the table and returns an error
  message, or None when the candidate is accepted.
- `help_text` - The help text the ask reader shows when the user asks
  for help, or None when there is no help.
  

**Returns**:

  The accepted cell value, or None for an empty nullable cell.

**Raises**:

- `WizardBack` - The user asked to return to the previous cell.
- `WizardCancelLevel` - The user cancelled the current level.
- `WizardAbort` - The user abandoned the whole wizard.

<a id="wizard_ui_bridge.bridge_helpers._cell_prompt"></a>

#### \_cell\_prompt

```python
def _cell_prompt(columns: Sequence[TableColumn], row: list[TableCell],
                 col_index: int, current: Optional[str]) -> str
```

Return the console prompt for one editable cell.

<a id="wizard_ui_bridge.bridge_helpers.cell_checker"></a>

#### cell\_checker

```python
def cell_checker(
    table: list[list[Optional[str]]], position: tuple[int, int],
    partial_check: Optional[PartialCheck]
) -> Callable[[Optional[str]], Optional[str]]
```

Return a per-cell check that records a candidate and validates it.

The candidate is in the table while partial_check sees it; a rejected
candidate is taken out again, so the cell keeps its accepted value
also when the user steps back instead of answering again.

<a id="wizard_ui_bridge.bridge_helpers._cell_value"></a>

#### \_cell\_value

```python
def _cell_value(answer: str | int, cell: TableCell,
                current: Optional[str]) -> tuple[Optional[str], Optional[str]]
```

Map a bridge answer to a rejection reason and a cell value.

The reason is None when the value can be used, and otherwise the
message to show the user before asking the cell again. A bool answer
is not a menu index and has no place in a table cell, so it is
rejected rather than read as the index bool inherits from int.

<a id="wizard_ui_bridge.bridge_helpers._kept_value"></a>

#### \_kept\_value

```python
def _kept_value(cell: TableCell,
                current: Optional[str]) -> tuple[Optional[str], Optional[str]]
```

Map keeping the current value to a reason and a cell value.

Keeping a cell that is already empty leaves it empty, which is the
same outcome as erasing it, so a cell that may not be left empty is
not emptied just because the user kept it.

<a id="wizard_ui_bridge.bridge_helpers._erased_value"></a>

#### \_erased\_value

```python
def _erased_value(cell: TableCell) -> tuple[Optional[str], Optional[str]]
```

Map an erase request to a reason and a cell value.

<a id="wizard_ui_bridge.bridge_helpers._indexed_value"></a>

#### \_indexed\_value

```python
def _indexed_value(index: int,
                   cell: TableCell) -> tuple[Optional[str], Optional[str]]
```

Map a 0-based choice index to a reason and a cell value.

<a id="wizard_ui_bridge.bridge_helpers._named_value"></a>

#### \_named\_value

```python
def _named_value(text: str,
                 cell: TableCell) -> tuple[Optional[str], Optional[str]]
```

Map answer text to a reason and a cell value.

A cell that offers choices accepts only those values, so its text is
matched against them by name the same way a single-choice question
matches a typed name.

<a id="wizard_ui_bridge.bridge_helpers._choice_result"></a>

#### \_choice\_result

```python
def _choice_result(
        match: Optional[str]) -> tuple[Optional[str], Optional[str]]
```

Return the cell result for a matched choice, or a rejection.

<a id="wizard_ui_bridge.bridge_helpers.int_text"></a>

#### int\_text

```python
def int_text(text: str) -> Optional[int]
```

Return an integer from text, or None when text is not an integer.

The text is read as Python's int() reads it: surrounding whitespace,
a sign, underscores between digits and the decimal digits of any
script are accepted, so ' +1_000 ' is 1000.

<a id="wizard_ui_bridge.bridge_helpers.out_of_range"></a>

#### out\_of\_range

```python
def out_of_range(value: int, min_value: Optional[int],
                 max_value: Optional[int]) -> bool
```

Return whether value lies outside the inclusive bounds.

<a id="wizard_ui_bridge.bridge_helpers.range_error"></a>

#### range\_error

```python
def range_error(min_value: Optional[int], max_value: Optional[int]) -> str
```

Return the message shown when an integer is out of range.

<a id="wizard_ui_bridge.bridge_helpers.ask_one"></a>

#### ask\_one

```python
def ask_one(reader: Callable[[Optional[str]], str | int],
            choices: Sequence[str],
            default: Optional[str],
            re_ask_reason: Optional[str],
            *,
            nullable: bool = False,
            start_value: Optional[str] = None) -> Optional[str]
```

Re-ask through reader until one valid choice is selected.

When nullable an empty answer selects no choice, which is reported
as None. Otherwise an empty answer selects default, or is re-asked
when default is None. With a start value an empty answer keeps it,
and the erase token is an empty answer.

**Raises**:

- `ValueError` - default or start_value is not one of choices, or
  default is combined with nullable.

<a id="wizard_ui_bridge.bridge_helpers.offered_choices"></a>

#### offered\_choices

```python
def offered_choices(choices: Sequence[str],
                    nullable: bool) -> list[tuple[str, Optional[str]]]
```

Return the (label, answer) entries a single-choice list offers.

The entries are in display order. A nullable choice is led by the
entry (NO_CHOICE, None) that selects no choice, so a list control
offers it like any other entry and maps a picked row to its answer
by position, even if one of choices is itself named NO_CHOICE.

<a id="wizard_ui_bridge.bridge_helpers.ask_many"></a>

#### ask\_many

```python
def ask_many(reader: Callable[[Optional[str]], str | int],
             choices: Sequence[str],
             default: Optional[Sequence[str]],
             min_select: int,
             max_select: Optional[int],
             re_ask_reason: Optional[str],
             one_based: bool,
             start_value: Optional[Sequence[str]] = None) -> list[str]
```

Re-ask through reader until a valid set of choices is selected.

An empty answer selects default, or nothing when default is None.
With a start value an empty answer keeps it instead, and the erase
token selects nothing.

**Raises**:

- `ValueError` - The arguments break a rule of check_multi_args().

<a id="wizard_ui_bridge.bridge_helpers._resolve_choice"></a>

#### \_resolve\_choice

```python
def _resolve_choice(answer: str | int, choices: Sequence[str],
                    default: Optional[str]) -> Optional[str]
```

Map a single-choice answer to a choice, or None to re-ask.

<a id="wizard_ui_bridge.bridge_helpers._resolve_multi"></a>

#### \_resolve\_multi

```python
def _resolve_multi(answer: str | int, choices: Sequence[str],
                   default: Optional[Sequence[str]], min_select: int,
                   max_select: Optional[int],
                   one_based: bool) -> tuple[Optional[list[str]], str]
```

Map a multi-choice answer to choices and an error to re-ask.

<a id="wizard_ui_bridge.bridge_helpers._multi_labels"></a>

#### \_multi\_labels

```python
def _multi_labels(answer: str | int, choices: Sequence[str],
                  default: Optional[Sequence[str]],
                  one_based: bool) -> Optional[list[str]]
```

Map a multi-choice answer to chosen labels, or None to re-ask.

An answer naming no choice, only commas and whitespace, is empty.

<a id="wizard_ui_bridge.bridge_helpers._tokens_to_labels"></a>

#### \_tokens\_to\_labels

```python
def _tokens_to_labels(text: str, choices: Sequence[str],
                      one_based: bool) -> Optional[list[str]]
```

Map a comma-separated answer to labels, or None to re-ask.

<a id="wizard_ui_bridge.bridge_helpers.match_token"></a>

#### match\_token

```python
def match_token(token: str, choices: Sequence[str],
                one_based: bool) -> Optional[str]
```

Map one menu index or name to a choice, or None when no match.

A token naming a choice exactly is that choice, also when it looks
like an index, such as a choice named '3'.

<a id="wizard_ui_bridge.bridge_helpers._best_match"></a>

#### \_best\_match

```python
def _best_match(token: str, choices: Sequence[str]) -> Optional[str]
```

Return the unique best name match for token, or None.

<a id="wizard_ui_bridge.bridge_helpers._choice_at_index"></a>

#### \_choice\_at\_index

```python
def _choice_at_index(index: int, choices: Sequence[str]) -> Optional[str]
```

Return the choice at a 0-based index, or None when out of range.

<a id="wizard_ui_bridge.bridge_helpers.multi_count_error"></a>

#### multi\_count\_error

```python
def multi_count_error(min_select: int, max_select: Optional[int]) -> str
```

Return the message shown when the selected count is not allowed.

<a id="wizard_ui_bridge.bridge_helpers.multi_count_message"></a>

#### multi\_count\_message

```python
def multi_count_message(count: int, min_select: int,
                        max_select: Optional[int]) -> Optional[str]
```

Return why count is not an allowed selection size, or None.

Every bridge accepts the same selection counts and explains a
rejected count with the same message, so each of them asks here
instead of repeating the bounds check and the wording.

<a id="wizard_ui_bridge.bridge_helpers._uniform"></a>

#### \_uniform

```python
def _uniform(values: list[_V], default: _V) -> _V
```

Return the value shared by every entry, or the default.

<a id="wizard_ui_bridge.bridge_helpers.new_row_template"></a>

#### new\_row\_template

```python
def new_row_template(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> list[TableCell]
```

Return the cell descriptors used for rows added to a table.

For each column, the new cell keeps the value, choices and nullable
flag shared by every template cell in that column. Where they differ
it falls back to no choices, not nullable and an empty value. The
empty value is an empty string for free text, but None, an empty
cell, when the column keeps its choices, as an empty string is not
one of them. A shared value is valid for shared choices, since every
template cell has been checked to hold one of its own choices.

<a id="wizard_ui_bridge.bridge_helpers._with_start"></a>

#### \_with\_start

```python
def _with_start(answer: _V, start: Optional[_A]) -> Union[_V, _A, str]
```

Return what a raw answer means for a question with a start value.

With a start value an empty answer keeps the start, and the erase
token becomes an empty answer. Otherwise answer is returned as it is.

<a id="wizard_ui_bridge.bridge_helpers._is_erase"></a>

#### \_is\_erase

```python
def _is_erase(answer: object) -> bool
```

Return whether a raw answer is the erase token.

<a id="wizard_ui_bridge.textual_bridge"></a>

# wizard\_ui\_bridge.textual\_bridge

Textual full-screen user interface bridge for the wizard.

This module provides the concrete Textual bridge used when the wizard
talks to a user through a real terminal. Each ask method runs a short
lived Textual application for one question and returns its result, which
keeps the one-question-at-a-time contract of WizardUiBridge while giving
the user a full-screen interface with selectable lists, check boxes,
whole forms and matrix forms. A table question is asked by the inherited
WizardUiBridge.ask_table() through ask_matrix_form().

Navigation keys exit a screen with no value and record which
WizardNavigation request to raise, so the bridge re-raises it after the
screen closes. Messages passed to show() and diagnostics written to
error_file() are buffered and rendered in the header of the next
screen, so nothing is written straight to the terminal where it would
corrupt the Textual display.

<a id="wizard_ui_bridge.textual_bridge._TextApp"></a>

## \_TextApp Objects

```python
class _TextApp(_NavApp[str])
```

Free-text screen returning the string the user typed.

<a id="wizard_ui_bridge.textual_bridge._TextApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(question: str,
             messages: list[str],
             value: str = '',
             password: bool = False) -> None
```

Store the prompt, buffered messages and input settings.

<a id="wizard_ui_bridge.textual_bridge._TextApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, the input field and the footer.

<a id="wizard_ui_bridge.textual_bridge._TextApp._entered"></a>

#### \_entered

```python
@on(Input.Submitted)
def _entered(event: Input.Submitted) -> None
```

Exit returning the entered text, empty when nothing typed.

<a id="wizard_ui_bridge.textual_bridge._PathApp"></a>

## \_PathApp Objects

```python
class _PathApp(_PathPick, _NavApp[str])
```

Path screen with a filesystem tree and editable path input.

<a id="wizard_ui_bridge.textual_bridge._PathApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(question: str, messages: list[str], options: PathAskOptions,
             value: Optional[str]) -> None
```

Store prompt, path options and initial input state.

<a id="wizard_ui_bridge.textual_bridge._PathApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, directory tree, path input and footer.

<a id="wizard_ui_bridge.textual_bridge._PathApp._submit_clicked"></a>

#### \_submit\_clicked

```python
@on(Button.Pressed, '#submit')
def _submit_clicked(_event: Button.Pressed) -> None
```

Submit the current input when the button is pressed.

<a id="wizard_ui_bridge.textual_bridge._PathApp._confirm"></a>

#### \_confirm

```python
def _confirm(value: str) -> None
```

Exit returning the confirmed path input.

<a id="wizard_ui_bridge.textual_bridge._ChoiceApp"></a>

## \_ChoiceApp Objects

```python
class _ChoiceApp(_NavApp[int])
```

Single-choice screen returning the chosen 0-based index.

<a id="wizard_ui_bridge.textual_bridge._ChoiceApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(question: str, choices: list[str], default_index: Optional[int],
             messages: list[str]) -> None
```

Store the prompt, choices and the index to highlight.

<a id="wizard_ui_bridge.textual_bridge._ChoiceApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, the option list and the footer.

<a id="wizard_ui_bridge.textual_bridge._ChoiceApp.on_mount"></a>

#### on\_mount

```python
def on_mount() -> None
```

Highlight the default option when one is given.

<a id="wizard_ui_bridge.textual_bridge._ChoiceApp._picked"></a>

#### \_picked

```python
@on(OptionList.OptionSelected)
def _picked(event: OptionList.OptionSelected) -> None
```

Exit returning the index of the selected option.

<a id="wizard_ui_bridge.textual_bridge._MultiApp"></a>

## \_MultiApp Objects

```python
class _MultiApp(_NavApp[list[int]])
```

Multi-choice screen returning the chosen 0-based indexes.

<a id="wizard_ui_bridge.textual_bridge._MultiApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(question: str, choices: list[str], preselected: list[int],
             min_select: int, max_select: Optional[int],
             messages: list[str]) -> None
```

Store the prompt, choices, preselection and count limits.

<a id="wizard_ui_bridge.textual_bridge._MultiApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, the check-box list, submit and footer.

<a id="wizard_ui_bridge.textual_bridge._MultiApp._selections"></a>

#### \_selections

```python
def _selections() -> list[Selection[int]]
```

Return one selection per choice, preselected as requested.

<a id="wizard_ui_bridge.textual_bridge._MultiApp._clicked"></a>

#### \_clicked

```python
@on(Button.Pressed)
def _clicked(_event: Button.Pressed) -> None
```

Treat a click on the submit button like the submit action.

<a id="wizard_ui_bridge.textual_bridge._MultiApp.action_submit"></a>

#### action\_submit

```python
def action_submit() -> None
```

Exit with the selection, or show why the count is wrong.

<a id="wizard_ui_bridge.textual_bridge._FormApp"></a>

## \_FormApp Objects

```python
class _FormApp(_NavApp[list[AnswerField]])
```

One screen showing every form field in a two-column grid.

The left column of each row is a label with the field's short
question and the right column an input widget chosen by the field
type: a text input, an integer input, a path input with a Browse
button, a check box, a drop-down, a check-box list, a text input with
a calendar Pick button for a date or date-time field, and a plain text
input for a float, time or duration field. A live validator, when
given, runs when the form is shown, to disable rows and write
prefills, and after each change to show advisory feedback as well.
On submit the validator runs first, then each enabled field is
validated, so the returned answers are complete and a choice that is
not nullable is always answered. The first field that fails gets the
keyboard focus.

A rejected field is named in the shared status line and its label is
shown in the error colour, so the user sees which of the fields on
the screen the message is about.

<a id="wizard_ui_bridge.textual_bridge._FormApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(question: str, fields: list[AskField], messages: list[str],
             validator: Optional[LiveFormValidator]) -> None
```

Store the prompt, fields, buffered messages and validator.

<a id="wizard_ui_bridge.textual_bridge._FormApp.compose"></a>

#### compose

```python
def compose() -> ComposeResult
```

Lay out the header, the field grid, submit and footer.

<a id="wizard_ui_bridge.textual_bridge._FormApp._field_widgets"></a>

#### \_field\_widgets

```python
def _field_widgets() -> Iterator[Widget]
```

Yield a label and an input widget for each field.

The inputs are built here, since a Textual input can only be
built while the app is running.

<a id="wizard_ui_bridge.textual_bridge._FormApp.on_mount"></a>

#### on\_mount

```python
def on_mount() -> None
```

Size the grid, validate it, focus the first enabled field.

The focus goes to the submit button instead when the validator
disables every field or the form has none, never to the scroll
around the fields.

The validator is called for the whole form, with None, to disable
the rows that start irrelevant and write any prefills, but its
message is not shown yet. Then each input records its answer as
seen, so the change event Textual posts as it mounts an input, or
as a prefill is written, is not taken as an edit.

<a id="wizard_ui_bridge.textual_bridge._FormApp._input_changed"></a>

#### \_input\_changed

```python
@on(Input.Changed)
def _input_changed(event: Input.Changed) -> None
```

React to a text, integer or path field change.

<a id="wizard_ui_bridge.textual_bridge._FormApp._input_blurred"></a>

#### \_input\_blurred

```python
@on(Input.Blurred)
def _input_blurred(event: Input.Blurred) -> None
```

Tidy the text of a field the user has left, see CellInput.tidy().

<a id="wizard_ui_bridge.textual_bridge._FormApp._select_changed"></a>

#### \_select\_changed

```python
@on(Select.Changed)
def _select_changed(event: Select.Changed) -> None
```

React to a choice drop-down change.

<a id="wizard_ui_bridge.textual_bridge._FormApp._checkbox_changed"></a>

#### \_checkbox\_changed

```python
@on(Checkbox.Changed)
def _checkbox_changed(event: Checkbox.Changed) -> None
```

React to a yes/no check-box change.

<a id="wizard_ui_bridge.textual_bridge._FormApp._multi_changed"></a>

#### \_multi\_changed

```python
@on(SelectionList.SelectedChanged)
def _multi_changed(event: SelectionList.SelectedChanged[int]) -> None
```

React to a multi-choice selection change.

<a id="wizard_ui_bridge.textual_bridge._FormApp._changed"></a>

#### \_changed

```python
def _changed(widget_id: Optional[str]) -> None
```

Update the changed answer and refresh the shown feedback.

Typing the '?' token into a date field opens its calendar.

<a id="wizard_ui_bridge.textual_bridge._FormApp._validate"></a>

#### \_validate

```python
def _validate(changed: Optional[int], live: bool) -> Optional[str]
```

Run the validator and return its message when invalid.

The disabled rows of its result are applied, and while the user
edits (live) its prefills too, which are ignored on submit.

<a id="wizard_ui_bridge.textual_bridge._FormApp._show_live"></a>

#### \_show\_live

```python
def _show_live(index: int, validator_message: str) -> None
```

Report an edited field's own error, else the validator's.

The changed field comes first, then the other fields the user has
edited, in form order, so a field keeps its error until it is
fixed, also when a prefill changes another field. A field
disabled by the validator is skipped, as on submit, so an
irrelevant field never blocks the user with its own error. This
gives a path, integer, choice or multi-choice field the same
immediate feedback while editing that the console bridge gives by
re-asking, instead of waiting for submit.

<a id="wizard_ui_bridge.textual_bridge._FormApp._apply_disabled"></a>

#### \_apply\_disabled

```python
def _apply_disabled(disable_row_idxs: tuple[int, ...]) -> None
```

Enable or disable each row to match the validator result.

A prefill aimed at a disabled row is still written, so the value
shows greyed and takes effect if the row is later enabled.

<a id="wizard_ui_bridge.textual_bridge._FormApp._submit_clicked"></a>

#### \_submit\_clicked

```python
@on(Button.Pressed, '#submit')
def _submit_clicked(_event: Button.Pressed) -> None
```

Submit the form when the submit button is pressed.

<a id="wizard_ui_bridge.textual_bridge._FormApp._dialog_clicked"></a>

#### \_dialog\_clicked

```python
@on(Button.Pressed, '.browse, .pick')
def _dialog_clicked(event: Button.Pressed) -> None
```

Open the directory picker or calendar of the clicked field.

<a id="wizard_ui_bridge.textual_bridge._FormApp.action_submit"></a>

#### action\_submit

```python
def action_submit() -> None
```

Validate the whole form and exit with its answers when valid.

The live validator runs first, so the rows it disables are not
checked. Every enabled field must then pass its own check, and
the first that does not gets the keyboard focus. Last the
validator must accept the form.

<a id="wizard_ui_bridge.textual_bridge._FormApp.answers"></a>

#### answers

```python
def answers() -> list[AnswerField]
```

Return the current answer of every field, in field order.

<a id="wizard_ui_bridge.textual_bridge._FormApp._first_error"></a>

#### \_first\_error

```python
def _first_error() -> Optional[tuple[int, str]]
```

Return the first enabled field's index and error, or None.

<a id="wizard_ui_bridge.textual_bridge._FormApp._report"></a>

#### \_report

```python
def _report(index: Optional[int], message: str) -> None
```

Show a message, naming and marking the field it complains of.

A message given no field index, such as one from the live
validator, is about the whole form: it is shown unchanged and no
field label is marked.

<a id="wizard_ui_bridge.textual_bridge._FormApp._set_status"></a>

#### \_set\_status

```python
def _set_status(message: str) -> None
```

Show a status message below the form.

<a id="wizard_ui_bridge.textual_bridge._FormApp._read_field"></a>

#### \_read\_field

```python
def _read_field(index: int) -> AnswerField
```

Return the current answer of one field read from its widget.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual"></a>

## WizardUiBridgeTextual Objects

```python
class WizardUiBridgeTextual(WizardUiBridge)
```

Bridge between the wizard and a Textual terminal interface.

Each ask method runs a short-lived Textual application for one
question and returns its result. Validation diagnostics written to
error_file() and messages passed to show() are buffered and rendered
in the header of the next question's screen, so nothing reaches the
terminal directly where it would corrupt the Textual display.

This bridge draws on the controlling terminal itself, so it takes no
streams. Use make_text_ui_bridge() to obtain this bridge when a
terminal is available and a console bridge otherwise.

The ask methods accept help_text but ignore it; ask_form() and
ask_matrix_form() show the help text of each field or cell as a
tooltip instead, and so does the inherited ask_table(), which asks
a table as a matrix form.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.__init__"></a>

#### \_\_init\_\_

```python
def __init__() -> None
```

Start with an empty diagnostics buffer and message list.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_text"></a>

#### ask\_text

```python
def ask_text(question: str,
             re_ask_reason: Optional[str] = None,
             nullable: bool = False,
             *,
             default: Optional[str] = None,
             sensitive: bool = False,
             start_value: Optional[str] = None,
             help_text: Optional[str] = None) -> Optional[str]
```

Ask for free text; see WizardUiBridge.ask_text.

The input starts with the start value, else the default.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_path"></a>

#### ask\_path

```python
def ask_path(question: str,
             re_ask_reason: Optional[str] = None,
             *,
             options: Optional[PathAskOptions] = None,
             help_text: Optional[str] = None) -> Optional[Path]
```

Ask for a path with a directory tree and editable path input.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_yes_no"></a>

#### ask\_yes\_no

```python
def ask_yes_no(question: str,
               default: bool,
               re_ask_reason: Optional[str] = None,
               *,
               start_value: Optional[bool] = None,
               help_text: Optional[str] = None) -> bool
```

Ask a yes/no question; see WizardUiBridge.ask_yes_no.

The start value, else the default, is highlighted.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_choice"></a>

#### ask\_choice

```python
def ask_choice(question: str,
               *,
               choices: Sequence[str],
               default: Optional[str] = None,
               re_ask_reason: Optional[str] = None,
               nullable: bool = False,
               start_value: Optional[str] = None,
               help_text: Optional[str] = None) -> Optional[str]
```

Ask the user to pick one choice; see ask_choice.

A nullable choice is offered with a leading '(none)' option that
selects no choice. The start value is highlighted, else '(none)'
when nullable, else the default.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_multi"></a>

#### ask\_multi

```python
def ask_multi(question: str,
              *,
              choices: Sequence[str],
              default: Optional[Sequence[str]] = None,
              min_select: int = 0,
              max_select: Optional[int] = None,
              re_ask_reason: Optional[str] = None,
              start_value: Optional[Sequence[str]] = None,
              help_text: Optional[str] = None) -> list[str]
```

Ask the user to pick several choices; see ask_multi.

The start value, else the default, is preselected.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_form"></a>

#### ask\_form

```python
def ask_form(
        long_question: str,
        ask_fields: AskFields,
        *,
        re_ask_reason: Optional[str] = None,
        partial_validator: Optional[PartialFormValidator] = None,
        live_validator: Optional[LiveFormValidator] = None) -> AnswerFields
```

Ask the user to fill a whole form on one screen; see ask_form.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.ask_matrix_form"></a>

#### ask\_matrix\_form

```python
def ask_matrix_form(request: MatrixRequest,
                    *,
                    re_ask_reason: Optional[str] = None) -> AnswerCells
```

Ask the user to fill a whole matrix on one screen; see base.

The matrix is shown as a grid of labels and inputs, with buttons
to resize it when its bounds allow, see _MatrixApp.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.supports_form_field"></a>

#### supports\_form\_field

```python
def supports_form_field(field: AskField) -> bool
```

Show every form field type; see WizardUiBridge.

The Textual form has a widget for each field type, including a
text input for float, time and duration fields and a text input
with a calendar Pick button for date and date-time fields. A
nullable choice field has a drop-down that can be left blank.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._run"></a>

#### \_run

```python
def _run(app: _NavApp[_T]) -> _T
```

Run one screen and translate its outcome.

A recorded navigation request is re-raised. A screen that ends
with no value, such as the built-in quit, is treated as an
abort.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._launch"></a>

#### \_launch

```python
def _launch(app: _NavApp[_T]) -> Optional[_T]
```

Run the app and return its result.

This is the only place that drives the terminal, so tests
override it to exercise the bridge without a real terminal.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._collect"></a>

#### \_collect

```python
def _collect(re_ask_reason: Optional[str]) -> list[str]
```

Drain buffered messages and append any re-ask reason.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual._drain_messages"></a>

#### \_drain\_messages

```python
def _drain_messages() -> list[str]
```

Return and clear buffered show() and diagnostic lines.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.error_file"></a>

#### error\_file

```python
def error_file() -> StringIO
```

Return the in-memory stream shown on the next screen.

<a id="wizard_ui_bridge.textual_bridge.WizardUiBridgeTextual.show"></a>

#### show

```python
def show(message: str) -> None
```

Buffer a message for the next question's screen.

A message shown when no further question follows is not
displayed, because only a Textual screen renders it.

<a id="wizard_ui_bridge.textual_bridge._choice_start"></a>

#### \_choice\_start

```python
def _choice_start(choices: Sequence[str], default: Optional[str],
                  nullable: bool, start_value: Optional[str]) -> Optional[int]
```

Return the index of the offered choice to highlight, or None.

That is the start value, else '(none)' when nullable, else the
default. A nullable choice offers '(none)' first, so the start value
is one further down.

<a id="wizard_ui_bridge._textual_cell"></a>

# wizard\_ui\_bridge.\_textual\_cell

The input of one form field or matrix cell in the Textual bridge.

A form row and a matrix cell show the same kinds of input: a text input
for text, integers and the typed values, a path input with a Browse
button, a check box, a drop-down, a check-box list, and a date or
date-time input with a calendar Pick button. :func:`build_input` builds
the :class:`CellInput` for one Ask*Cell (every Ask*Field is one too),
which reads the current answer value, reports the input's own validation
error, writes a prefill into the input, enables or disables it, and opens
the directory picker or the calendar of a path or date input.

The input gets the id '{prefix}_{key}', such as 'field_3' in a form or
'cell_1_2' in a matrix, and its Browse or Pick button the id
'browse_{key}' or 'pick_{key}' and the class 'browse' or 'pick', so a
screen maps the id of an event's widget back to its field or cell.

The width hint of a cell sizes the text part of its input. Without one,
a compact input, as in a matrix, gets the width of
wizard_ui_bridge.matrix_helpers.compact_width(), and a compact path or
date input gets a narrow '…' button instead of Browse or Pick.

Textual posts a Changed event when an Input or a Select holding a value
is mounted, which reaches the screen after its on_mount, so such an
event is not a change by the user. :meth:`CellInput.settle` records the
answer and error of a mounted input, and :meth:`CellInput.take_change`
tells whether an event really changed them.

<a id="wizard_ui_bridge._textual_cell.CellInput"></a>

## CellInput Objects

```python
class CellInput()
```

The built input of one field or cell, and how to use it.

main is the input the user types in or selects from, which carries
the id of the field or cell, and button the Browse or Pick button of
a path or date input. widget is the widget to mount: main, or a row
of main and its button.

<a id="wizard_ui_bridge._textual_cell.CellInput.__init__"></a>

#### \_\_init\_\_

```python
def __init__(cell: AskCell,
             main: Widget,
             button: Optional[Button] = None) -> None
```

Store the cell and its widgets, with no answer seen yet.

<a id="wizard_ui_bridge._textual_cell.CellInput.value"></a>

#### value

```python
def value() -> Optional[PrefillValueType]
```

Return the current answer value read from the input.

An empty input gives the default, None when nullable, or an empty
string for text. An input that fails its own check, such as text
that is not a valid answer or too few chosen items, reads as not
answered (see form_helpers.unanswered_value()), and error() tells
why.

<a id="wizard_ui_bridge._textual_cell.CellInput.answer"></a>

#### answer

```python
def answer() -> AnswerCell
```

Return the current answer of the field or cell.

<a id="wizard_ui_bridge._textual_cell.CellInput.error"></a>

#### error

```python
def error() -> Optional[str]
```

Return the input's own validation error, or None when valid.

<a id="wizard_ui_bridge._textual_cell.CellInput.settle"></a>

#### settle

```python
def settle() -> None
```

Record what the input holds as seen, once mounted.

<a id="wizard_ui_bridge._textual_cell.CellInput.take_change"></a>

#### take\_change

```python
def take_change() -> bool
```

Return whether what the input holds changed since last seen.

What it holds now is recorded as seen, so an event that only
repeats it, such as the one Textual posts when the input is
mounted, is not taken as a change. The content is compared, not
the answer, since different text can give the same answer and
error, such as an empty and an unreadable integer.

<a id="wizard_ui_bridge._textual_cell.CellInput._content"></a>

#### \_content

```python
def _content() -> object
```

Return what the input holds: its text, choice or selection.

<a id="wizard_ui_bridge._textual_cell.CellInput.write"></a>

#### write

```python
def write(value: PrefillValueType) -> None
```

Write a prefill value into the input, even when it is disabled.

The value has been checked against the cell type, see
wizard_ui_bridge.form_helpers.prefill_value(). Setting the widget
value raises the framework's change event, so the screen updates
as if the user had typed it; an equal value raises none. A text
input already showing the value, in any way of writing it such as
'2.50' for 2.5, keeps its text.

<a id="wizard_ui_bridge._textual_cell.CellInput.tidy"></a>

#### tidy

```python
def tidy() -> None
```

Rewrite the text of a text input the user has left, if needed.

A duration holding a valid value is rewritten into the preferred
way of its style when its style asks for it, see
wizard_ui_bridge.parse.tidy_text(). Setting the value raises
Input.Changed, so the answer refreshes as after typing.

<a id="wizard_ui_bridge._textual_cell.CellInput.set_enabled"></a>

#### set\_enabled

```python
def set_enabled(enabled: bool) -> None
```

Enable or disable the input and any button beside it.

<a id="wizard_ui_bridge._textual_cell.CellInput.wants_calendar"></a>

#### wants\_calendar

```python
def wants_calendar() -> bool
```

Return whether a date input holds the calendar pick token.

Typing the '?' token into a date or date-time input is an
alternative to pressing the Pick button. The token is left in the
input until the calendar closes, when it is replaced by the
picked date or cleared on cancel.

<a id="wizard_ui_bridge._textual_cell.CellInput.open_dialog"></a>

#### open\_dialog

```python
def open_dialog() -> None
```

Open the directory picker or the calendar of the input.

The picker is seeded with the path typed so far and the calendar
with the date typed so far.

<a id="wizard_ui_bridge._textual_cell.CellInput._text"></a>

#### \_text

```python
def _text() -> str
```

Return the text of a text input.

<a id="wizard_ui_bridge._textual_cell.CellInput._path_picked"></a>

#### \_path\_picked

```python
def _path_picked(result: Optional[str]) -> None
```

Fill the path input with the picked path, if any.

Setting the input value raises Input.Changed, so the answer and
the validator update as if the user had typed the path.

<a id="wizard_ui_bridge._textual_cell.CellInput._date_picked"></a>

#### \_date\_picked

```python
def _date_picked(result: Optional[date]) -> None
```

Fill the date input with the picked date, if any.

A cancelled calendar clears a lingering pick token; a picked date
replaces the input, keeping any time part of a date-time input.
Setting the value raises Input.Changed, so the answer refreshes.

<a id="wizard_ui_bridge._textual_cell.build_input"></a>

#### build\_input

```python
def build_input(cell: AskCell,
                prefix: str,
                key: str,
                compact: bool = False) -> CellInput
```

Build the input of an input cell or field, see the module docstring.

A label cell has no input and must not be passed. The help text of
the cell is the tooltip of the input.

<a id="wizard_ui_bridge._textual_cell._main_widget"></a>

#### \_main\_widget

```python
def _main_widget(cell: AskCell, widget_id: str) -> Widget
```

Return the input the user types in or selects from for a cell.

<a id="wizard_ui_bridge._textual_cell._start_text"></a>

#### \_start\_text

```python
def _start_text(cell: AskCell) -> Optional[str]
```

Return the start text of a cell shown as a text input, else None.

That is the formatted start value, else the default, else ''.

<a id="wizard_ui_bridge._textual_cell._optional_text"></a>

#### \_optional\_text

```python
def _optional_text(value: Optional[Union[int, Path]]) -> str
```

Return the input text of an integer or path, or '' for None.

<a id="wizard_ui_bridge._textual_cell._choice_select"></a>

#### \_choice\_select

```python
def _choice_select(cell: AskChoiceCell, widget_id: str) -> Select[str]
```

Return a drop-down for a choice cell, blank when no default.

It starts with the start value, else the default, else blank.

<a id="wizard_ui_bridge._textual_cell._multi_selection"></a>

#### \_multi\_selection

```python
def _multi_selection(cell: AskMultiChoiceCell,
                     widget_id: str) -> SelectionList[int]
```

Return a check-box list for a multi-choice cell.

<a id="wizard_ui_bridge._textual_cell._button_for"></a>

#### \_button\_for

```python
def _button_for(cell: AskCell, key: str, compact: bool) -> Optional[Button]
```

Return the Browse or Pick button of a path or date cell, else None.

<a id="wizard_ui_bridge._textual_cell._apply_width"></a>

#### \_apply\_width

```python
def _apply_width(widget: Widget, width: Optional[int]) -> None
```

Size an input to a width hint in characters, if one is given.

The hint is the width of the text part, so the border and padding
of the input are added. A check box has no text part and keeps its
size. The minimum width is set too, since an auto-sized grid column,
as in a matrix, is as wide as its widgets' content and minimum width.

<a id="wizard_ui_bridge._textual_cell._text_value"></a>

#### \_text\_value

```python
def _text_value(cell: AskCell, text: str) -> Optional[PrefillValueType]
```

Return the answer value of a cell shown as a text input.

<a id="wizard_ui_bridge._textual_cell._picked_value"></a>

#### \_picked\_value

```python
def _picked_value(cell: AskCell, main: Widget) -> Optional[PrefillValueType]
```

Return the answer value of a check box, drop-down or list.

<a id="wizard_ui_bridge._textual_cell._text_error"></a>

#### \_text\_error

```python
def _text_error(cell: AskCell, text: str) -> Optional[str]
```

Return the own error of a cell shown as a text input, or None.

<a id="wizard_ui_bridge._textual_cell._set_multi"></a>

#### \_set\_multi

```python
def _set_multi(selection: SelectionList[int], cell: AskCell,
               members: Union[list[str], tuple[str, ...]]) -> None
```

Select exactly the given members in a check-box list.

