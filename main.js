const { app, BrowserWindow, powerSaveBlocker, screen } = require('electron');

let mainWindow;
let idAntissono;

function createWindow() {
  const displays = screen.getAllDisplays();
  
  // Procura por um monitor que NÃO seja o principal (Primary)
  let targetDisplay = displays.find(display => display.id !== screen.getPrimaryDisplay().id);
  
  // Se não encontrar um segundo monitor, usa o que estiver disponível
  if (!targetDisplay) {
    targetDisplay = screen.getPrimaryDisplay();
  }

  mainWindow = new BrowserWindow({
    x: targetDisplay.bounds.x,
    y: targetDisplay.bounds.y,
    width: targetDisplay.bounds.width,
    height: targetDisplay.bounds.height,
    fullscreen: true,
    transparent: true,
    frame: false,
    alwaysOnTop: true,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false
    }
  });

  mainWindow.loadFile('index.html');
  idAntissono = powerSaveBlocker.start('prevent-display-sleep');
}

app.whenReady().then(() => {
  createWindow();
});

app.on('window-all-closed', function () {
  if (idAntissono !== undefined) powerSaveBlocker.stop(idAntissono);
  if (process.platform !== 'darwin') app.quit();
});
