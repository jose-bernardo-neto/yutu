; The Yutu installer. Build it with installer.ps1, which passes the version.
; It has two screens to click: install, then finish. It needs no administrator.
#ifndef Version
  #error Run installer.ps1 instead
#endif

[Setup]
AppId={{6E0D1C52-3B0B-4E0E-9A55-7B1C2F6A9D41}
AppName=Yutu
AppVersion={#Version}
AppPublisher=Yutu
VersionInfoVersion={#Version}
PrivilegesRequired=lowest
DefaultDirName={autopf}\Yutu
DisableWelcomePage=no
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableReadyPage=yes
ShowLanguageDialog=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
UninstallDisplayIcon={app}\Yutu.exe
SourceDir=..
OutputDir={#Folder}
OutputBaseFilename=Yutu-Setup-{#Version}
SetupIconFile=assets\yutu.ico
WizardStyle=modern dark windows11 hidebevels
WizardBackColor=#0F1115
WizardImageFile=installer\welcome-*.png
WizardSmallImageFile=
; ffmpeg.exe and ffprobe.exe are nearly the same: a dictionary larger than one of them stores the second almost for free.
Compression={#Packing}
LZMADictionarySize=131072
SolidCompression=yes
RestartApplications=no

[Languages]
; Windows' own language picks one of these; the first is for every other language.
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "br"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "pt"; MessagesFile: "compiler:Languages\Portuguese.isl"

[Messages]
en.WelcomeLabel1=Hi! Let's install Yutu
en.WelcomeLabel2=Yutu downloads videos, playlists and channels from YouTube.%n%nEverything it needs is included. Just click Install.
en.FinishedHeadingLabel=All done!
en.FinishedLabel=Yutu is installed. You'll find it on the desktop and in the Start menu.
en.FinishedLabelNoIcons=Yutu is installed.
br.WelcomeLabel1=Oi! Vamos instalar o Yutu
br.WelcomeLabel2=O Yutu baixa vídeos, playlists e canais do YouTube.%n%nTudo o que ele precisa já vem junto. É só clicar em Instalar.
br.FinishedHeadingLabel=Tudo pronto!
br.FinishedLabel=O Yutu foi instalado. Ele está na área de trabalho e no menu Iniciar.
br.FinishedLabelNoIcons=O Yutu foi instalado.
pt.WelcomeLabel1=Olá! Vamos instalar o Yutu
pt.WelcomeLabel2=O Yutu descarrega vídeos, playlists e canais do YouTube.%n%nTudo o que precisa já vem incluído. Basta clicar em Instalar.
pt.FinishedHeadingLabel=Tudo pronto!
pt.FinishedLabel=O Yutu foi instalado. Está no ambiente de trabalho e no menu Iniciar.
pt.FinishedLabelNoIcons=O Yutu foi instalado.
; Only seen when Yutu is open during an update.
en.WizardPreparing=Yutu is open
en.PreparingDesc=It has to close to be updated.
en.ApplicationsFound=Click Next and I'll close Yutu and carry on. If something is downloading, let it finish first.
br.WizardPreparing=O Yutu está aberto
br.PreparingDesc=Ele precisa fechar para ser atualizado.
br.ApplicationsFound=Clique em Avançar que eu fecho o Yutu e continuo. Se houver algo baixando, espere terminar primeiro.
pt.WizardPreparing=O Yutu está aberto
pt.PreparingDesc=Precisa de fechar para ser atualizado.
pt.ApplicationsFound=Clique em Seguinte para eu fechar o Yutu e continuar. Se houver algo a descarregar, espere que termine primeiro.
; Shown under the title of both screens; the buttons already say it.
en.ClickNext=
br.ClickNext=
pt.ClickNext=
en.ClickFinish=
br.ClickFinish=
pt.ClickFinish=

[CustomMessages]
en.Open=Open Yutu now
br.Open=Abrir o Yutu agora
pt.Open=Abrir o Yutu agora
en.OldProcessor=This computer's processor is too old for Yutu.
br.OldProcessor=O processador deste computador é antigo demais para o Yutu.
pt.OldProcessor=O processador deste computador é demasiado antigo para o Yutu.

[Files]
; Needed before the first screen, so they come first: reaching a later file means unpacking all before it.
Source: "installer\sleep.png"; Flags: dontcopy noencryption
Source: "installer\finish-250.png"; Flags: dontcopy noencryption
Source: "build\Yutu.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "tools\vcruntime140.dll"; DestDir: "{app}"; Flags: ignoreversion
Source: "build\assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs
Source: "installer\licenses\*"; DestDir: "{app}\licenses"; Flags: ignoreversion
Source: "tools\yt-dlp.exe"; DestDir: "{app}\tools"; Flags: ignoreversion
Source: "tools\node.exe"; DestDir: "{app}\tools"; Flags: ignoreversion
Source: "tools\ffmpeg.exe"; DestDir: "{app}\tools"; Flags: ignoreversion
Source: "tools\ffprobe.exe"; DestDir: "{app}\tools"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Yutu"; Filename: "{app}\Yutu.exe"
Name: "{autodesktop}\Yutu"; Filename: "{app}\Yutu.exe"

[Run]
Filename: "{app}\Yutu.exe"; Description: "{cm:Open}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
; Windows can't delete a program that is open, nor the downloads it is running.
Filename: "{sys}\taskkill.exe"; Parameters: "/F /T /IM Yutu.exe"; Flags: runhidden; RunOnceId: "Close"

[Code]
function IsProcessorFeaturePresent(Feature: Cardinal): BOOL; external 'IsProcessorFeaturePresent@kernel32.dll stdcall';

{ Yutu is built for processors with AVX2 (feature 40). }
function InitializeSetup: Boolean;
begin
  Result := IsProcessorFeaturePresent(40);
  if not Result then
    SuppressibleMsgBox(CustomMessage('OldProcessor'), mbCriticalError, MB_OK, IDOK);
end;

{ The first screen starts the installation, so its button says that. When Yutu is open, a sentence is enough: the
  choice to close it is already made, and Cancel is there too. }
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpWelcome then
    WizardForm.NextButton.Caption := SetupMessage(msgButtonInstall);
  if CurPageID = wpPreparing then begin
    WizardForm.PreparingErrorBitmapImage.Visible := False;
    WizardForm.PreparingMemo.Visible := False;
    WizardForm.PreparingYesRadio.Visible := False;
    WizardForm.PreparingNoRadio.Visible := False;
  end;
end;

{ The mascot sleeps while the files are copied, and points up at the end. }
procedure InitializeWizard;
var
  Nap: TBitmapImage;
  Top: Integer;
begin
  ExtractTemporaryFile('sleep.png');
  ExtractTemporaryFile('finish-250.png');
  WizardForm.WizardBitmapImage2.PngImage.LoadFromFile(ExpandConstant('{tmp}\finish-250.png'));

  WizardForm.FilenameLabel.Visible := False;

  Nap := TBitmapImage.Create(WizardForm);
  Nap.Parent := WizardForm.InstallingPage;
  Top := WizardForm.ProgressGauge.Top + WizardForm.ProgressGauge.Height + ScaleY(16);
  Nap.Height := WizardForm.InstallingPage.ClientHeight - Top;
  Nap.Width := Nap.Height;
  Nap.Top := Top;
  Nap.Left := (WizardForm.InstallingPage.ClientWidth - Nap.Width) div 2;
  Nap.Stretch := True;
  Nap.BackColor := $15110F; { WizardBackColor, blue first }
  Nap.PngImage.LoadFromFile(ExpandConstant('{tmp}\sleep.png'));
end;
