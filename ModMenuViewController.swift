import UIKit

class ModMenuViewController: UIViewController {
    
    private var floatingButton: UIButton!
    private var menuView: UIView!
    private var isMenuVisible: Bool = false

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .clear
        setupFloatingButton()
        setupMenuView()
    }

    private func setupFloatingButton() {
        floatingButton = UIButton(type: .system)
        floatingButton.frame = CGRect(x: 20, y: 100, width: 60, height: 60)
        floatingButton.backgroundColor = .systemRed
        floatingButton.setTitle("FF", for: .normal)
        floatingButton.setTitleColor(.white, for: .normal)
        floatingButton.titleLabel?.font = UIFont.boldSystemFont(ofSize: 20)
        floatingButton.layer.cornerRadius = 30
        floatingButton.layer.shadowColor = UIColor.black.cgColor
        floatingButton.layer.shadowOpacity = 0.5
        floatingButton.layer.shadowOffset = CGSize(width: 0, height: 2)
        floatingButton.addTarget(self, action: #selector(toggleMenu), for: .touchUpInside)
        
        let panGesture = UIPanGestureRecognizer(target: self, action: #selector(handlePan(_:)))
        floatingButton.addGestureRecognizer(panGesture)
        
        view.addSubview(floatingButton)
    }

    private func setupMenuView() {
        menuView = UIView(frame: CGRect(x: 100, y: 100, width: 280, height: 320))
        menuView.backgroundColor = UIColor(white: 0.1, alpha: 0.9)
        menuView.layer.cornerRadius = 12
        menuView.layer.borderWidth = 1
        menuView.layer.borderColor = UIColor.systemRed.cgColor
        menuView.isHidden = true

        let titleLabel = UILabel(frame: CGRect(x: 0, y: 10, width: 280, height: 30))
        titleLabel.text = "FF VIP MOD MENU"
        titleLabel.textColor = .white
        titleLabel.textAlignment = .center
        titleLabel.font = UIFont.boldSystemFont(ofSize: 16)
        menuView.addSubview(titleLabel)

        let features = ["Aimbot Lock", "ESP Line", "ESP Box", "Wallhack", "Speed Hack 2x"]
        var yOffset: CGFloat = 50

        for feature in features {
            let switchLabel = UILabel(frame: CGRect(x: 20, y: yOffset, width: 180, height: 30))
            switchLabel.text = feature
            switchLabel.textColor = .white
            switchLabel.font = UIFont.systemFont(ofSize: 14)
            menuView.addSubview(switchLabel)

            let toggle = UISwitch(frame: CGRect(x: 210, y: yOffset, width: 50, height: 30))
            toggle.isOn = false
            toggle.addTarget(self, action: #selector(switchChanged(_:)), for: .valueChanged)
            menuView.addSubview(toggle)

            yOffset += 50
        }

        view.addSubview(menuView)
    }

    @objc private func toggleMenu() {
        isMenuVisible.toggle()
        menuView.isHidden = !isMenuVisible
    }

    @objc private func handlePan(_ gesture: UIPanGestureRecognizer) {
        let translation = gesture.translation(in: view)
        guard let button = gesture.view else { return }
        
        button.center = CGPoint(x: button.center.x + translation.x, y: button.center.y + translation.y)
        gesture.setTranslation(.zero, in: view)
    }

    @objc private func switchChanged(_ sender: UISwitch) {
        // Xu ly logic bat tat tinh nang hack
    }
}