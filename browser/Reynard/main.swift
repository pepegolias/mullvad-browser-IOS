//
//  main.swift
//  Reynard
//
//  Created by Minh Ton on 1/2/26.
//

import Foundation
import GeckoView
import UIKit
import Darwin

LocalizationBundle.activate()
_ = NotificationCenter.default.addObserver(forName: Notification.Name("GeckoView.BuildMenu"), object: nil, queue: .main) { notification in
    guard let builder = notification.object as? UIMenuBuilder else { return }
    ApplicationMenuBuilder.build(with: builder)
}

_ = NotificationCenter.default.addObserver(forName: UIApplication.didFinishLaunchingNotification, object: nil, queue: .main) { _ in
    _ = TabManagementStore.shared
    _ = FaviconStore.shared
    _ = HistoryStore.shared
    _ = SitePermissionStore.shared
    HomepageWallpaper.loadImage()
    LaunchState.doAfterUIBecomesActive { HomepageRootViewController.preloadFavoriteFavicons() }
}

GeckoRuntime.main(argc: CommandLine.argc, argv: CommandLine.unsafeArgv)
