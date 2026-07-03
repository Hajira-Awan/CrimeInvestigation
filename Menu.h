#ifndef MENU_H
#define MENU_H

#include "InvestigationSystem.h"
#include <string>
using namespace std;

// Print a formatted menu header with border
void printHeader(string title);

// Sub-menu functions
void caseMenu(InvestigationSystem& sys);
void personnelMenu(InvestigationSystem& sys);
void suspectMenu(InvestigationSystem& sys);
void evidenceMenu(InvestigationSystem& sys);

#endif
