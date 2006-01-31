#include "interface.h"

#define ADD(s) textviewer->browser->add(s);
void show_readme_fr(TextViewer *textviewer)
{
textviewer->browser->clear();
	ADD("VBA Express");
	ADD("");
	ADD("Auteur:   Asher256, 2005-2006");
	ADD("Site Web: https://www.asher256.com/projects/vbaexpress");
	ADD("");
	ADD("");
	ADD("VBA Express est un frontend pour l'émulateur Gameboy Advance: VisualBoyAdvance");
	ADD("Il vous permettra de configurer aisément l'affichage, le son, les contrôles, etc. ");
	ADD("Sans oublier que vous pouvez lancer vos jeux par son biais sans passer par la");
	ADD("	");
	ADD("");
	textviewer->show();
}

#define ADD(s) textviewer->browser->add(s);
void show_readme_en(TextViewer *textviewer)
{
textviewer->browser->clear();
	ADD("VBA Express");
	ADD("");
	ADD("Author:   Asher256, 2005-2006");
	ADD("Website:  https://www.asher256.com/projects/vbaexpress");
	ADD("");
	ADD("VBA Express is a VisualBoyAdvance frontend.");
	ADD("	");
	ADD("");
	textviewer->show();
}
