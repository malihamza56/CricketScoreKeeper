import tkinter as tk
from src.configs.logger import logger
from src.ui.screens.home import HomeScreen


class ScoreKeeperApp():

    try:
        
        def __init__(self):
            
            try:
                        
                logger.info("Roow Window Constructor Initialized...")
                self.root = tk.Tk()
                
                # Main window settings
                self.root.title("Cricket League Scorekeeper")
                self.root.geometry("1300x900")
                self.root.minsize(900, 600)

                # Main application background
                self.root.configure(bg="#0B1120")

                # Main container for application screens
                self.container = tk.Frame(
                    self.root,
                    bg="#0B1120"
                )

                self.container.pack(
                    fill="both",
                    expand=True
                )
                
                self.home_screen = HomeScreen(self.container)
                logger.info("Root window created !")
                
                
            except Exception as e:
                logger.error(f"Failed to Create Root Window | {e}")
                raise
    
    except Exception as e:
        logger.error(f"Failed to Initialize constructor | {e}")
        raise

    def run(self):
        
        try:
            logger.info("Application Started...")
            
            self.root.mainloop()
            
        except Exception as e:
            logger.error(f"Failed to start application | An un-excpected error occured |  {e}")
            raise
        
        finally:
            logger.info("Application Closed !")
            
            
            