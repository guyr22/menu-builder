#!/usr/bin/env python3
"""
Python version of the Harbu Darbu Java application
"""

from harbu_darbu.database.map_database import MapDatabase
from harbu_darbu.models.target import Target
from harbu_darbu.models.assassination_attempt import AssassinationAttempt
from harbu_darbu.options.print_song_option import PrintSongOption
from harbu_darbu.options.add_target_option import AddTargetOption
from harbu_darbu.options.remove_option import RemoveOption
from harbu_darbu.options.show_record_option import ShowRecordOption
from harbu_darbu.options.show_records_option import ShowRecordsOption
from harbu_darbu.options.war_mode_option import WarModeOption
from harbu_darbu.options.hisol_tomat_option import HisolTomatOption
from harbu_darbu.options.attempt_assassination_option import AttemptAssassinationOption
from menu_builder_library.menu_builder import MenuBuilder
from menu_builder_library.menu.numerical_menu import NumericalMenu
from menu_builder_library.menu.text_menu import TextMenu
from menu_builder_library.menu_runner.menu_runner import MenuRunner


def main():
    # Initialize databases
    target_database = MapDatabase({}, "Targets")
    assassination_attempt_database = MapDatabase({}, "Assassination Attempts")
    
    # Build menu structure
    root_builder = MenuBuilder.root_builder(NumericalMenu("Harbu Darbu"))
    
    # Build Targets submenu
    targets_menu = (MenuBuilder
                   .builder(NumericalMenu("Targets"), 
                           root_menu=root_builder.root_menu, 
                           menu_orchestrator=root_builder.menu_orchestrator)
                   .add_instant_back_to_root_option(AddTargetOption(target_database))
                   .add_option(RemoveOption(target_database))
                   .add_option(ShowRecordsOption(target_database))
                   .add_option(ShowRecordOption(target_database))
                   .add_exit()
                   .build())
    
    # Build Full War submenu
    full_war_menu = (MenuBuilder
                    .builder(TextMenu("Full War"), 
                            root_menu=root_builder.root_menu, 
                            menu_orchestrator=root_builder.menu_orchestrator)
                    .add_option(WarModeOption(assassination_attempt_database))
                    .add_option(HisolTomatOption())
                    .build())
    
    # Build Assassination Attempts submenu
    assassination_menu = (MenuBuilder
                         .builder(TextMenu("Assassination Attempts"), 
                                 root_menu=root_builder.root_menu, 
                                 menu_orchestrator=root_builder.menu_orchestrator)
                         .add_option(ShowRecordOption(assassination_attempt_database))
                         .add_option(ShowRecordsOption(assassination_attempt_database))
                         .add_menu(full_war_menu)
                         .add_exit()
                         .build())
    
    # Build main menu
    menu_runner = (root_builder
                   .add_option(PrintSongOption())
                   .add_menu(targets_menu)
                   .add_menu(assassination_menu)
                   .add_option(AttemptAssassinationOption(target_database, assassination_attempt_database))
                   .add_exit()
                   .root_build())
    
    # Run the menu
    menu_runner.run_menu()


if __name__ == "__main__":
    main()
