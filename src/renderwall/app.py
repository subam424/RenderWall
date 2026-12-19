import os
import signal
import objc
from Foundation import NSObject, NSNotificationCenter
from AppKit import (
    NSApplication,
    NSApp,
    NSRunningApplication,
    NSApplicationActivationPolicyAccessory,
    NSApplicationDidChangeScreenParametersNotification,
    NSStatusBar,
    NSSquareStatusItemLength,
    NSImage,
    NSMenu,
    NSMenuItem,
)

from .desktop import DesktopWindowController


class AppDelegate(NSObject):
    def init(self):
        self = objc.super(AppDelegate, self).init()
        if self is None:
            return None
        self.status_item = None
        self.desktop = DesktopWindowController()
        return self

    def applicationDidFinishLaunching_(self, notification):
        NSApp.setActivationPolicy_(NSApplicationActivationPolicyAccessory)
        self.setup_menu_bar()
        self.desktop.setup()

        NSNotificationCenter.defaultCenter().addObserver_selector_name_object_(
            self,
            "onScreenParametersChanged:",
            NSApplicationDidChangeScreenParametersNotification,
            None,
        )

    def onScreenParametersChanged_(self, notification):
        self.desktop.update_frame()

    def applicationWillTerminate_(self, notification):
        NSNotificationCenter.defaultCenter().removeObserver_(self)

    @objc.python_method
    def setup_menu_bar(self):
        self.status_item = NSStatusBar.systemStatusBar().statusItemWithLength_(
            NSSquareStatusItemLength
        )

        button = self.status_item.button()
        if button:
            image = NSImage.imageWithSystemSymbolName_accessibilityDescription_(
                "play.desktopcomputer", "RenderWall"
            )
            button.setImage_(image)

        menu = NSMenu.alloc().init()

        test_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Test Click", "onTestClick:", "t"
        )
        test_item.setTarget_(self)
        menu.addItem_(test_item)
        menu.addItem_(NSMenuItem.separatorItem())

        quit_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Quit", "terminate:", "q"
        )
        menu.addItem_(quit_item)

        self.status_item.setMenu_(menu)

    def onTestClick_(self, sender):
        print("RenderWall menu item clicked!")


def run():
    current_pid = os.getpid()
    for app in NSRunningApplication.runningApplicationsWithBundleIdentifier_("org.python.python"):
        if app.processIdentifier() != current_pid and "renderwall" in str(app.executableURL()):
            print("RenderWall is already running.")
            return

    signal.signal(signal.SIGINT, signal.SIG_DFL)
    app = NSApplication.sharedApplication()
    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)
    app.run()